"""Heuristic diagnostics for Unreal Engine and native compiler logs."""
import re
from collections import Counter
from pathlib import Path

PATTERNS = [("fatal", re.compile(r"\bfatal error\b|\bFATAL:", re.I)),
            ("error", re.compile(r"\berror\s*(?:C\d{4}|\w+)?\s*[:(]|\bError:\s*", re.I)),
            ("warning", re.compile(r"\bwarning\s*(?:C\d{4}|\w+)?\s*[:(]|\bWarning:\s*", re.I))]
HINTS = [(re.compile(r"Unable to find plugin|Could not find plugin", re.I), "Check the plugin name, .uplugin file, path, and enabled state."),
         (re.compile(r"module .* could not be found|Could not find module", re.I), "Check module names and Build.cs dependencies."),
         (re.compile(r"unresolved external symbol|LNK\d{4}", re.I), "Check module dependencies, symbol exports, and compiled source files."),
         (re.compile(r"does not name a type|unknown type name|C2065", re.I), "Check includes, namespaces, spelling, and module dependency boundaries."),
         (re.compile(r"out of memory|not enough memory", re.I), "Reduce parallel build jobs and close memory-heavy applications.")]

def analyze_log_text(text):
    diagnostics = []
    lines = text.splitlines()
    for number, line in enumerate(lines, 1):
        for severity, pattern in PATTERNS:
            if pattern.search(line):
                diagnostics.append({"line": number, "severity": severity, "message": line.strip()})
                break
    hints = []
    for pattern, hint in HINTS:
        count = sum(bool(pattern.search(item["message"])) for item in diagnostics)
        if count:
            hints.append({"pattern": pattern.pattern, "hint": hint, "matches": count})
    counts = Counter(item["severity"] for item in diagnostics)
    return {"total_lines": len(lines), "diagnostic_count": len(diagnostics),
            "counts": {key: counts.get(key, 0) for key in ("fatal", "error", "warning")},
            "diagnostics": diagnostics, "hints": hints}

def analyze_log_file(log_file):
    path = Path(log_file).expanduser().resolve()
    if not path.is_file():
        raise FileNotFoundError(f"Log file not found: {path}")
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = raw.decode("utf-16", errors="replace")
    report = analyze_log_text(text)
    report["log_file"] = str(path)
    return report
