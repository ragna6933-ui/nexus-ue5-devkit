"""Read-only inspection of Unreal Engine project descriptors."""
import json
from pathlib import Path

class ProjectError(ValueError):
    """Invalid or unreadable .uproject descriptor."""

def inspect_project(project_file):
    path = Path(project_file).expanduser().resolve()
    if not path.is_file():
        raise ProjectError(f"Project descriptor not found: {path}")
    if path.suffix.lower() != ".uproject":
        raise ProjectError(f"Expected a .uproject file, got: {path.name}")
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ProjectError(f"Unable to parse {path.name}: {exc}") from exc
    if not isinstance(data, dict):
        raise ProjectError("Project descriptor root must be a JSON object.")
    modules = data.get("Modules", [])
    plugins = data.get("Plugins", [])
    modules = modules if isinstance(modules, list) else []
    plugins = plugins if isinstance(plugins, list) else []
    dirs = {name: (path.parent / name).is_dir() for name in ("Config", "Content", "Source", "Plugins")}
    return {"project_file": str(path), "project_name": path.stem,
            "engine_association": data.get("EngineAssociation"),
            "modules": [{"name": m.get("Name"), "type": m.get("Type"),
                         "loading_phase": m.get("LoadingPhase")} for m in modules if isinstance(m, dict)],
            "plugins": [{"name": p.get("Name"), "enabled": p.get("Enabled", True)}
                        for p in plugins if isinstance(p, dict)],
            "directories": dirs, "has_source": dirs["Source"], "has_content": dirs["Content"]}

def validate_project(project_file):
    report = inspect_project(project_file)
    findings = []
    if not report["modules"] and not report["has_source"]:
        findings.append("No modules or Source directory found; this may be Blueprint-only.")
    if not report["has_content"]:
        findings.append("Content directory is missing.")
    return findings
