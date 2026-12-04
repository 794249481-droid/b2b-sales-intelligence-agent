import json
import re
from datetime import date

BUYING = re.compile(r"\b(quote|报价|price|价格|order|订单|buy|购买|sample|样品|MOQ|数量|pcs|件|套)\b", re.I)
URGENCY = re.compile(r"\b(today|asap|urgent|尽快|今天|马上|急|交期|交货|deadline|截止)\b", re.I)
PAYMENT = re.compile(r"\b(pay|payment|付款|定金|deposit|invoice|发票|balance|尾款)\b", re.I)
UNANSWERED = re.compile(r"\?|？")


def _messages(customer):
    return [m for m in customer.get("messages", []) if isinstance(m, dict) and m.get("text")]


def _evidence(messages, pattern, limit=1):
    return [m["text"].strip() for m in messages if pattern.search(m["text"])][:limit]


def analyze_customer(customer):
    name = str(customer.get("name") or "Unnamed customer")
    messages = _messages(customer)
    customer_text = [m for m in messages if str(m.get("role", "")).lower() in {"customer", "buyer", "client"}]
    texts = [m["text"] for m in customer_text]
    joined = " ".join(texts)
    buying = bool(BUYING.search(joined))
    urgency = bool(URGENCY.search(joined))
    payment = bool(PAYMENT.search(joined))
    questions = len([t for t in texts if UNANSWERED.search(t)])
    score = 0
    score += 4 if buying else 0
    score += 2 if urgency else 0
    score += 2 if payment else 0
    score += 1 if questions else 0
    grade = "S" if score >= 7 else "A" if score >= 5 else "B" if score >= 2 else "C"
    risks = []
    if questions >= 2:
        risks.append("multiple questions may be unanswered")
    if urgency and not payment:
        risks.append("urgent request without payment confirmation")
    if not messages:
        risks.append("no usable messages")
    action = "Confirm requirements, price and next step today." if buying else "Send a useful qualification question and a relevant example."
    if payment:
        action = "Confirm payment terms, delivery milestone and owner for the next action."
    return {
        "name": name,
        "grade": grade,
        "score": score,
        "message_count": len(messages),
        "buying_signal": buying,
        "urgency_signal": urgency,
        "payment_signal": payment,
        "risks": risks,
        "action": action,
        "evidence": (_evidence(customer_text, BUYING) or _evidence(customer_text, URGENCY) or texts[:1]),
    }


def analyze_document(document):
    customers = document.get("customers", []) if isinstance(document, dict) else []
    analyses = [analyze_customer(c) for c in customers if isinstance(c, dict)]
    analyses.sort(key=lambda x: (-x["score"], x["name"]))
    return {"generated_on": date.today().isoformat(), "customer_count": len(analyses), "customers": analyses}


def render_markdown(result):
    lines = ["# B2B Sales Opportunity Report", "", f"Generated: {result['generated_on']}", f"Customers: {result['customer_count']}", "", "| Customer | Grade | Score | Signals | Next action |", "|---|---:|---:|---|---|"]
    for c in result["customers"]:
        signals = ", ".join(k.replace("_signal", "") for k in ("buying_signal", "urgency_signal", "payment_signal") if c[k]) or "none"
        lines.append(f"| {c['name']} | {c['grade']} | {c['score']} | {signals} | {c['action']} |")
    lines += ["", "## Evidence and risks", ""]
    for c in result["customers"]:
        lines.append(f"### {c['name']} ({c['grade']})")
        lines.append(f"- Evidence: {c['evidence'][0] if c['evidence'] else 'No evidence in input.'}")
        lines.append(f"- Risks: {', '.join(c['risks']) if c['risks'] else 'None detected by baseline rules.'}")
    return "\n".join(lines) + "\n"


def render_json(result):
    return json.dumps(result, ensure_ascii=False, indent=2) + "\n"

