"""Command line interface."""
import argparse
import json
import sys
from pathlib import Path
from .logs import analyze_log_file
from .project import ProjectError, inspect_project, validate_project

def main(argv=None):
    parser = argparse.ArgumentParser(prog="nexus-ue5", description="Read-only Unreal project and build-log diagnostics.")
    sub = parser.add_subparsers(dest="command", required=True)
    for name, arg in (("analyze-project", "project_file"), ("analyze-log", "log_file")):
        cmd = sub.add_parser(name)
        cmd.add_argument(arg)
        cmd.add_argument("--format", choices=("json", "markdown"), default="markdown")
        cmd.add_argument("--output")
    val = sub.add_parser("validate-project")
    val.add_argument("project_file")
    try:
        args = parser.parse_args(argv)
        if args.command == "validate-project":
            findings = validate_project(args.project_file)
            print("\n".join("- " + f for f in findings) if findings else "No known issues found.")
            return 1 if findings else 0
        report = inspect_project(args.project_file) if args.command == "analyze-project" else analyze_log_file(args.log_file)
        if args.format == "json":
            rendered = json.dumps(report, indent=2)
        else:
            rendered = "# NEXUS UE5 DevKit Report\n\n" + "\n".join(f"- **{k}:** {v}" for k, v in report.items() if k not in ("diagnostics", "hints"))
            if "diagnostics" in report:
                rendered += "\n\n## Diagnostics\n" + ("\n".join(f"- Line {d['line']} ({d['severity']}): {d['message']}" for d in report["diagnostics"]) or "\nNo recognized diagnostics.")
                rendered += "\n\n## Suggested checks\n" + ("\n".join("- " + h["hint"] for h in report["hints"]) or "\nNo pattern-specific suggestions.")
        if args.output:
            Path(args.output).expanduser().write_text(rendered + "\n", encoding="utf-8")
            print(f"Report written to {args.output}")
        else:
            print(rendered)
        return 1 if args.command == "analyze-log" and report["counts"]["error"] + report["counts"]["fatal"] else 0
    except (ProjectError, OSError, UnicodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
