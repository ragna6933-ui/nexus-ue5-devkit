import json
import pytest
from nexus_ue5_devkit.project import ProjectError, inspect_project, validate_project
from nexus_ue5_devkit.logs import analyze_log_text

def test_project_inspection(tmp_path):
    (tmp_path / "Content").mkdir()
    (tmp_path / "Source").mkdir()
    p = tmp_path / "Demo.uproject"
    p.write_text(json.dumps({"EngineAssociation": "5.4", "Modules": [{"Name": "Demo", "Type": "Runtime"}], "Plugins": [{"Name": "EnhancedInput", "Enabled": True}]}))
    result = inspect_project(p)
    assert result["project_name"] == "Demo"
    assert result["modules"][0]["name"] == "Demo"
    assert result["plugins"][0]["enabled"] is True
    assert validate_project(p) == []

def test_invalid_descriptor(tmp_path):
    p = tmp_path / "bad.uproject"
    p.write_text("not json")
    with pytest.raises(ProjectError):
        inspect_project(p)

def test_log_diagnostics():
    result = analyze_log_text("error C2065: missing type\nwarning C4996: deprecated\nfatal error LNK1120: unresolved external")
    assert result["counts"] == {"fatal": 1, "error": 1, "warning": 1}
    assert result["diagnostic_count"] == 3
    assert result["hints"]
