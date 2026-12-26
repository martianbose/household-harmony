import json, pathlib, re, sys
from jsonschema import Draft202012Validator
PATS = [re.compile(p) for p in [r"AKIA[0-9A-Z]{16}", r"ghp_[A-Za-z0-9]{36}", r"\b\d{3}-\d{2}-\d{4}\b", r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"]]
SUFFIXES = {".py", ".json", ".md", ".yml", ".yaml", ".mmd"}
def main():
    root = pathlib.Path(__file__).resolve().parent.parent
    schema = json.loads((root / "schemas/study_check.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    v = Draft202012Validator(schema)
    data = json.loads((root / "data/sample_kids_plan.json").read_text(encoding="utf-8"))
    for item in data.get("items", []):
        v.validate(item)
    json.loads((root / "data/sample_ledger.json").read_text(encoding="utf-8"))
    hits = [f"{p}:{i}" for p in root.rglob("*") if p.is_file() and ".git" not in p.parts and "__pycache__" not in p.parts and p.suffix in SUFFIXES for i, line in enumerate(p.read_text(encoding="utf-8", errors="ignore").splitlines(), 1) if any(pat.search(line) for pat in PATS)]
    if hits:
        raise AssertionError("PII/secret hits: " + ", ".join(hits))
    print("OK")
    return 0
if __name__ == "__main__":
    sys.exit(main())
