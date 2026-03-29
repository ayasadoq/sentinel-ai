import re

SQLI_PATTERNS = [
    (r"(?i)('\s*OR\s*'1'\s*=\s*'1)", "Classic OR-based bypass"),
    (r"(?i)(;\s*DROP\s+TABLE)", "Destructive DROP TABLE injection"),
    (r"(?i)(UNION\s+SELECT)", "UNION-based data extraction"),
    (r"(?i)(--\s*$)", "Comment-based injection terminator"),
    (r"(?i)(xp_cmdshell)", "MSSQL command execution"),
    (r"(?i)(SLEEP\s*\(\d+\))", "Time-based blind injection"),
    (r"(?i)(BENCHMARK\s*\()", "MySQL time-based injection"),
    (r"(?i)(EXEC(\s|\()+(xp|sp)_)", "Stored procedure injection"),
]

def scan_code(snippet: str) -> dict:
    result = {"findings": [], "safe": True}
    for pattern, label in SQLI_PATTERNS:
        matches = re.findall(pattern, snippet)
        if matches:
            result["safe"] = False
            result["findings"].append({
                "pattern": label,
                "matches": [m if isinstance(m, str) else m[0] for m in matches]
            })
    return result