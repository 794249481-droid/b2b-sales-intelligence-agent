# B2B Sales Intelligence Agent

> Turn sanitized customer-chat exports into a short, evidence-based follow-up plan.

一个可本地运行的 B2B 销售机会分析 Agent。它读取脱敏后的聊天 JSON，识别客户阶段、需求、风险和下一步动作，并生成 Markdown 报告。默认不调用外部 API，不上传聊天内容。

## Why this project

Sales teams often have plenty of chat history but no consistent way to answer three questions: **who matters now, why, and what should happen next?** This project provides a deterministic baseline that is easy to audit and can later be connected to an LLM.

## Features

- customer-level opportunity scoring (S/A/B/C)
- evidence snippets copied from the input only
- risk flags for payment, delivery, price and unanswered requests
- concise follow-up actions and suggested timing
- Markdown and JSON output
- local-first privacy model; no network dependency

## Quick start

```bash
python -m sales_intelligence examples/sample_chats.json --format md --output report.md
```

Input shape:

```json
{"customers":[{"name":"Customer A","messages":[{"role":"customer","text":"Please quote 100 units for May."}]}]}
```

Try the sample:

```bash
python -m sales_intelligence examples/sample_chats.json
```

## Privacy

Remove names, phone numbers, email addresses, account IDs, order numbers and company-specific pricing before sharing data. The sample data is synthetic. This tool is decision support, not an autonomous sales representative.

## Roadmap

1. configurable industry rules
2. CSV/XLSX adapters
3. optional local LLM provider
4. evaluation set for precision and false-positive review

## License

MIT. See [LICENSE](LICENSE).

中文说明见 [README.zh-CN.md](README.zh-CN.md)。

