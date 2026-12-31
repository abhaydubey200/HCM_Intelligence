"""Repository guard for rules in CLAUDE.md that a machine can check.

Fails the build when:
  1. a floating-point type is used in money-related code (rule 6);
  2. an UNVERIFIED marker appears in shipped backend code (definition of done);
  3. an em-dash appears in product docs, agent definitions or code (writing style);
  4. an agent definition has invalid front matter or a name that does not match its file;
  5. a secrets or env file is tracked.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MONEY_PATH = re.compile(r"(payroll|money|compensation|salary|tax|statutory|pay_)", re.I)
FLOAT = re.compile(r"\bfloat\b")
EM_DASH = "\u2014"
FLOAT_JAVA = re.compile(r"\b(float|double|Float|Double)\b")
STYLE_GLOBS = ["CLAUDE.md", "README.md", "docs/**/*.md", ".claude/**/*.md", "backend/**/*.java", "intelligence/**/*.py", "infra/**/*.tf", "frontend/src/**/*.ts", "frontend/src/**/*.tsx"]


def tracked() -> list[Path]:
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return [ROOT / p for p in out.splitlines()]


def main() -> int:
    errors: list[str] = []
    files = tracked()
    rel = {f: f.relative_to(ROOT).as_posix() for f in files}

    for f in files:
        r = rel[f]
        if r.startswith("backend/src/main/") and r.endswith(".java"):
            text = f.read_text(encoding="utf-8")
            if MONEY_PATH.search(r) and FLOAT_JAVA.search(text):
                errors.append(f"{r}: floating point used in money-related code; use BigDecimal (rule 6)")
            if "UNVERIFIED" in text:
                errors.append(f"{r}: UNVERIFIED value in shipped code (definition of done)")
        if r.startswith("intelligence/src/") and r.endswith(".py"):
            text = f.read_text(encoding="utf-8")
            if MONEY_PATH.search(r) and FLOAT.search(text):
                errors.append(f"{r}: float used in money-related code; use Decimal (rule 6)")
            if "UNVERIFIED" in text:
                errors.append(f"{r}: UNVERIFIED value in shipped code (definition of done)")
        name = f.name
        if name == ".env" or (name.startswith(".env.") and name != ".env.example") or name.endswith((".pem", ".key")):
            errors.append(f"{r}: secrets or env file must not be committed")

    style = set()
    for g in STYLE_GLOBS:
        style.update(p for p in ROOT.glob(g) if p in rel)
    for f in sorted(style):
        if EM_DASH in f.read_text(encoding="utf-8", errors="ignore"):
            errors.append(f"{rel[f]}: contains an em-dash (writing style)")

    for f in sorted((ROOT / ".claude" / "agents").glob("*.md")):
        head = f.read_text(encoding="utf-8").split("---")
        if len(head) < 3 or not re.search(rf"^name: {re.escape(f.stem)}$", head[1], re.M):
            errors.append(f"{rel.get(f, f)}: agent front matter missing or name does not match file")
        for key in ("description:", "tools:"):
            if key not in head[1]:
                errors.append(f"{rel.get(f, f)}: agent front matter missing {key}")

    for e in errors:
        print(f"::error::{e}")
    print(f"constitution check: {len(files)} files, {len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
