# NEXUS UE5 DevKit

**An open-source, local-first toolkit for inspecting Unreal Engine projects, diagnosing build logs, and producing actionable project reports.**

> Status: early development. The current release is a Python CLI foundation; it does not modify Unreal projects or claim to replace UnrealBuildTool.

## Features

- Discover and validate `.uproject` files.
- Summarize project modules, plugins, engine association, and source layout.
- Scan Unreal build logs for errors, warnings, fatal errors, and common actionable patterns.
- Generate deterministic JSON and Markdown reports.
- Run locally; no API key, telemetry, or network connection is required.
- Safe by default: analysis is read-only.

## Requirements

- Python 3.10+
- Windows, Linux, or macOS
- Unreal Engine installation is not required for log and project-file analysis.

## Quick start

```bash
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate
python -m pip install -e ".[dev]"
nexus-ue5 analyze-project path/to/Game.uproject --format markdown
nexus-ue5 analyze-log path/to/Build.log --format markdown
```

Or run without installing the package:

```bash
python -m nexus_ue5_devkit.cli --help
```

## Commands

### Inspect a project

```bash
nexus-ue5 analyze-project ./MyGame/MyGame.uproject --format json --output project-report.json
```

### Diagnose a build log

```bash
nexus-ue5 analyze-log ./Saved/Logs/MyGame.log --format markdown --output build-report.md
```

### Validate a project descriptor

```bash
nexus-ue5 validate-project ./MyGame/MyGame.uproject
```

Exit codes: `0` success, `1` analysis/validation findings, `2` usage or input error.

## What it checks

The project analyzer reads the JSON descriptor and inspects source/config/content directories. The log analyzer recognizes common Unreal/Clang/MSVC diagnostic patterns and groups repeated messages. Diagnostics are heuristics: always verify suggested fixes against your engine version and full build context.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## Roadmap

- [x] Read-only project descriptor inspection
- [x] Build-log diagnostic extraction
- [x] JSON and Markdown reports
- [x] Unit tests and CI workflow
- [ ] MSBuild/UnrealBuildTool log fixtures from multiple UE versions
- [ ] Optional editor integration (no project mutation by default)
- [ ] Plugin and module dependency graph
- [ ] Exportable HTML report

## Contributing

Issues and pull requests are welcome. Please include a minimal anonymized log excerpt, Unreal Engine version, operating system, and reproduction steps when reporting a diagnostic bug. Never upload proprietary source code, credentials, or unredacted private build logs.

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## License

MIT. See [LICENSE](LICENSE).
