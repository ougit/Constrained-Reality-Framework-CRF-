#!/usr/bin/env python3
"""
embed_zc.py — Extract body of a CRF_TASK_ZCxx_*.tex file for verbatim
embedding into CRF Complete Edition Part E.

Operations:
  1. Locate \\begin{document} ... \\end{document}
  2. Extract body (no \\maketitle command stays; \\tableofcontents stays
     because Part E redefines it to no-op as Part D does).
  3. Demote section levels:
       \\section{...}     -> \\subsection{...}
       \\subsection{...}  -> \\subsubsection{...}
       \\subsubsection{...} -> \\paragraph{...}
  4. Strip \\maketitle (Part E does not want individual paper titles).
  5. Preserve labels and content otherwise.

CUIP No-Loss compliance:
  - The source file is NEVER modified. This script writes a transformed
    copy. The original is preserved bit-for-bit in /mnt/project/.
  - Section demotion is mechanical (regex on line-start commands only),
    avoiding any in-text accidental hit.
"""
import re
import sys
from pathlib import Path


def extract_body(text: str) -> str:
    """Return content between \\begin{document} and \\end{document}."""
    begin = re.search(r"\\begin\{document\}", text)
    end = re.search(r"\\end\{document\}", text)
    if not begin or not end:
        raise ValueError("Cannot find document boundaries")
    return text[begin.end() : end.start()]


def demote_sections(body: str) -> str:
    """Demote \\section/\\subsection/\\subsubsection by one level.

    Only matches line-leading commands to avoid touching prose mentions.
    The replacement is done in reverse order (deepest first) so that
    a section is not re-demoted by a later rule.
    """
    # Process line by line so anchored ^ behaves intuitively
    out_lines = []
    for line in body.splitlines(keepends=True):
        # subsubsection -> paragraph
        if re.match(r"^\s*\\subsubsection\b", line):
            line = re.sub(r"\\subsubsection", r"\\paragraph", line, count=1)
        # subsection -> subsubsection
        elif re.match(r"^\s*\\subsection\b", line):
            line = re.sub(r"\\subsection", r"\\subsubsection", line, count=1)
        # section -> subsection (skip \section*{...} starred forms too)
        elif re.match(r"^\s*\\section\b", line):
            line = re.sub(r"\\section", r"\\subsection", line, count=1)
        out_lines.append(line)
    return "".join(out_lines)


def strip_commands(body: str) -> str:
    """Remove \\maketitle (Part E does not display individual paper titles)."""
    body = re.sub(r"^\s*\\maketitle\s*$", "", body, flags=re.MULTILINE)
    # \tableofcontents stays — Part E redefines it to no-op (as Part D does)
    return body


def transform(text: str) -> str:
    body = extract_body(text)
    body = strip_commands(body)
    body = demote_sections(body)
    return body


def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: embed_zc.py <input.tex> <output.tex>")
    src = Path(sys.argv[1])
    dst = Path(sys.argv[2])
    raw = src.read_text(encoding="utf-8")
    body = transform(raw)
    dst.write_text(body, encoding="utf-8")
    n_lines_in = raw.count("\n")
    n_lines_out = body.count("\n")
    print(f"  {src.name}: {n_lines_in} -> {n_lines_out} lines")


if __name__ == "__main__":
    main()
