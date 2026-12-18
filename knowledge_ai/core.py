"""Documentation impact analysis with explicit references and audit-friendly output."""
from __future__ import annotations
from dataclasses import asdict, dataclass
from pathlib import Path

@dataclass(frozen=True)
class Finding:
    article: str
    changed_files: list[str]
    reason: str
    status: str = "review_required"

def scan(changed_files: list[str], root: Path) -> list[Finding]:
    """Flag articles containing exact path references; never modify source files."""
    if not root.is_dir():
        raise ValueError("Knowledge directory does not exist")
    paths = sorted({p.strip().replace("\\", "/") for p in changed_files if p.strip()})
    findings = []
    for article in sorted(root.rglob("*")):
        if not article.is_file() or article.suffix.lower() not in (".md", ".mdx"):
            continue
        content = article.read_text(encoding="utf-8")
        hits = [p for p in paths if p in content]
        if hits:
            findings.append(Finding(str(article.relative_to(root)), hits, "explicit_path_reference"))
    return findings

def report(changed_files: list[str], root: Path) -> dict:
    findings = scan(changed_files, root)
    count = sum(1 for p in root.rglob("*") if p.is_file() and p.suffix.lower() in (".md", ".mdx"))
    return {"changed_files": len(set(changed_files)), "articles_scanned": count,
            "findings": [asdict(f) for f in findings],
            "disclaimer": "Potential impact only; human review required."}
