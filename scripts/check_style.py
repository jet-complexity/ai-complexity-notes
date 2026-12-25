#!/usr/bin/env python3
"""Style and compilation linter for ai-complexity-notes papers."""
import re
import sys
from pathlib import Path

def check_tex(tex_path: Path) -> int:
    text = tex_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    errors = []
    warnings = []

    # Strip comments line-by-line (keeping escaped \%)
    clean_lines = [re.sub(r"(?<!\\)%.*$", "", l) for l in lines]
    clean_text = "\n".join(clean_lines)

    # 1. Forbidden environments / commands
    if re.search(r"\\begin\{(tabular|table)\*?\}", clean_text):
        errors.append("Forbidden tabular/table environment found (Nikolai's style forbids tables).")
    if r"\emptyset" in clean_text:
        errors.append("Found \\emptyset; use \\varnothing instead.")
    if re.search(r"\\(bigl|bigr|Bigl|Bigr|biggl|biggr|Biggl|Biggr)\b", clean_text):
        errors.append("Found \\bigl/\\Bigl/\\bigg sizing; use \\left and \\right instead.")
    if re.search(r"(?<!\\)\\\(", clean_text) or re.search(r"(?<!\\)\\\)", clean_text):
        errors.append("Found \\(...\\) inline math; use $...$ instead.")
    if re.search(r"\\section\*?\{Introduction\}", clean_text):
        errors.append("Section titled 'Introduction'; name Section 1 after the topic instead.")
    if re.search(r"\\tilde\b", clean_text):
        warnings.append("Found \\tilde (check if \\widetilde should be used for asymptotic O/Omega).")
    if re.search(r"\b(et al\.|fanin)\b", clean_text):
        errors.append("Found forbidden phrase 'et al.' or 'fanin'; name all authors / write 'fan-in'.")
    if re.search(r"(/home/|\.worktrees|origin-main-ref)", clean_text):
        errors.append("Found private local path or internal repository reference in TeX source.")

    # 2. Non-ASCII accented characters (check for common Latin accented letters)
    for i, l in enumerate(clean_lines, 1):
        non_ascii = [ch for ch in l if ord(ch) > 127]
        if non_ascii:
            errors.append(f"Line {i}: Non-ASCII character(s) {set(non_ascii)!r}; use TeX accent commands.")

    # 3. \paragraph inside proof environment
    in_proof = False
    for i, l in enumerate(clean_lines, 1):
        if r"\begin{proof}" in l:
            in_proof = True
        if in_proof and r"\paragraph" in l:
            errors.append(f"Line {i}: \\paragraph used inside proof environment.")
        if r"\end{proof}" in l:
            in_proof = False

    # 4. Informal cost/payment words in prose
    for i, l in enumerate(clean_lines, 1):
        if re.search(r"\b(cheap|cheaper|cheapest|costly|expensive|budget|budgets|pay|pays|paying|paid)\b", l, re.I):
            # Allow inside citation keys or filenames/URLs
            stripped = re.sub(r"\\(cite|url|href|texttt|label|Cref|ref)\{[^}]*\}", "", l)
            if re.search(r"\b(cheap|cheaper|cheapest|costly|expensive|budget|budgets|pay|pays|paying|paid)\b", stripped, re.I):
                warnings.append(f"Line {i}: Possible informal cost/payment word: {l.strip()[:100]}")

    # 5. Check log file if present
    log_path = tex_path.with_suffix(".log")
    if log_path.exists():
        log_text = log_path.read_text(encoding="utf-8", errors="ignore")
        for pat, desc in [
            (r"Undefined control sequence", "Undefined control sequence in .log"),
            (r"There were undefined references", "Undefined references in .log"),
            (r"Citation `.*' on page .* undefined", "Undefined citation in .log"),
            (r"LaTeX Error:", "LaTeX error in .log"),
        ]:
            if re.search(pat, log_text):
                errors.append(desc)
        overfull = re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log_text)
        bad_overfull = [float(x) for x in overfull if float(x) > 12.0]
        if bad_overfull:
            warnings.append(f"{len(bad_overfull)} overfull hbox(es) > 12pt (max {max(bad_overfull):.1f}pt).")
    else:
        warnings.append("No .log file found; run pdflatex first.")

    print(f"=== Style check: {tex_path} ===")
    print(f"Lines: {len(lines)} | Errors: {len(errors)} | Warnings: {len(warnings)}")
    for e in errors:
        print(f"  [ERROR] {e}")
    for w in warnings[:25]:
        print(f"  [WARN]  {w}")
    if len(warnings) > 25:
        print(f"  ... ({len(warnings) - 25} more warnings)")
    return 1 if errors else 0

if __name__ == "__main__":
    rc = 0
    for arg in sys.argv[1:]:
        rc |= check_tex(Path(arg))
    sys.exit(rc)
