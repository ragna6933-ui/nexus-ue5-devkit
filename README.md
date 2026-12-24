# NEXUS UE5 DevKit

**A free, local-first command-line toolkit for inspecting Unreal Engine projects and diagnosing build logs.**

> Early development: v0.1.0. Independent community software; not an official Epic Games product. It does not replace UnrealBuildTool or guarantee a fix for every diagnostic.

## Features

- Reads `.uproject` descriptors and summarizes modules, plugins, engine association, and common folders.
- Checks basic project structure and reports possible issues.
- Scans Unreal Engine and native compiler logs for recognizable errors, warnings, and fatal errors.
- Suggests conservative next checks for common plugin, module, linker, C++ type, and memory errors.
- Produces JSON or Markdown reports.
- Runs locally without an API key, telemetry, or network access.

## Requirements

- Python 3.10+
- Windows, Linux, or macOS
- Unreal Engine need not be installed to inspect a descriptor or saved log.

## Install (Windows PowerShell)

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

On macOS/Linux activate with `source .venv/bin/activate` instead.

## Usage

```powershell
# Inspect a project
nexus-ue5 analyze-project "C:\Path\To\MyGame.uproject"

# Save a JSON report
nexus-ue5 analyze-project "C:\Path\To\MyGame.uproject" --format json --output project-report.json

# Analyze an Unreal build log
nexus-ue5 analyze-log "C:\Path\To\Build.log"

# Save a Markdown report
nexus-ue5 analyze-log "C:\Path\To\Build.log" --format markdown --output build-report.md

# Validate basic structure
nexus-ue5 validate-project "C:\Path\To\MyGame.uproject"
```

Run without installing the console command: `python -m nexus_ue5_devkit.cli --help`.

## Exit codes

- `0`: command completed without detected errors (or validation passed)
- `1`: validation findings or build errors/fatal errors detected
- `2`: invalid input, unreadable file, or command error

## Safety and limitations

NEXUS currently performs read-only analysis. It does not edit project files, invoke UnrealBuildTool, compile a game, or send files to an AI service. Log matching is heuristic; review full compiler output and verify suggestions against your engine/compiler versions. Never publish proprietary source, private logs, credentials, or API keys.

## Development

```powershell
python -m pip install -e ".[dev]"
pytest
```

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## Roadmap

- [x] `.uproject` descriptor inspection and basic validation
- [x] Build-log diagnostic extraction
- [x] JSON and Markdown reports
- [x] Unit tests and CI matrix
- [ ] More real-world anonymized UE 5.x log fixtures
- [ ] Module/plugin dependency graph
- [ ] Optional Unreal Editor integration
- [ ] HTML report output

## License

MIT. See [LICENSE](LICENSE).
