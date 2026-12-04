import argparse
import json
from pathlib import Path

from .core import analyze_document, render_json, render_markdown


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze sanitized B2B chat exports")
    parser.add_argument("input", type=Path)
    parser.add_argument("--format", choices=["md", "json"], default="md")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    result = analyze_document(data)
    output = render_markdown(result) if args.format == "md" else render_json(result)
    if args.output:
        args.output.write_text(output, encoding="utf-8")
    else:
        print(output)


if __name__ == "__main__":
    main()

