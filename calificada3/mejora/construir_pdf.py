"""Convierte la guía de estudio a PDF con pdflatex."""

from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent
MD = ROOT / "estudio_replica_y_exposicion.md"
TEX = ROOT / "estudio_replica_y_exposicion.tex"


def escape(text: str) -> str:
    math = []

    def hold(match):
        math.append(match.group(0))
        return f"@@M{len(math) - 1}@@"

    text = re.sub(r"\\\(.+?\\\)", hold, text)
    text = text.replace("\\", r"\textbackslash{}")
    for char, rep in {
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }.items():
        text = text.replace(char, rep)
    text = re.sub(r"`([^`]+)`", lambda m: r"\texttt{" + m.group(1) + "}", text)
    text = re.sub(r"\*\*(.+?)\*\*", lambda m: r"\textbf{" + m.group(1) + "}", text)
    for i, block in enumerate(math):
        text = text.replace(f"@@M{i}@@", block)
    return text


def convert(md: str) -> str:
    lines = md.splitlines()
    out = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            buf = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            body = "\n".join(buf)
            out.append("\\begin{lstlisting}\n" + body + "\n\\end{lstlisting}")
            i += 1
            continue
        if line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|\s*-+", lines[i + 1]):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i])
                i += 1
            parsed = [[escape(c.strip()) for c in row.strip("|").split("|")] for row in rows]
            header, body = parsed[0], parsed[2:]
            n = len(header)
            if n <= 2:
                cols = "lX"
            elif n == 3:
                cols = "lXX"
            else:
                cols = "l" + "X" * (n - 1)
            out.append("\\begin{tabularx}{\\textwidth}{" + cols + "}")
            out.append("\\toprule")
            out.append(" & ".join(header) + r" \\")
            out.append("\\midrule")
            for row in body:
                out.append(" & ".join(row) + r" \\")
            out.append("\\bottomrule")
            out.append("\\end{tabularx}")
            out.append("")
            continue
        if line.startswith("### "):
            out.append("\\subsubsection*{" + escape(line[4:]) + "}")
        elif line.startswith("## "):
            out.append("\\subsection*{" + escape(line[3:]) + "}")
        elif line.startswith("# "):
            out.append("\\section*{" + escape(line[2:]) + "}")
        elif line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(escape(lines[i][2:]))
                i += 1
            out.append("\\begin{itemize}")
            out.extend(r"\item " + item for item in items)
            out.append("\\end{itemize}")
            continue
        elif line.strip() == "---":
            out.append(r"\medskip\noindent\rule{\textwidth}{0.4pt}\medskip")
        elif line.strip() == "":
            out.append("")
        else:
            out.append(escape(line))
        i += 1
    return "\n".join(out)


def main():
    body = convert(MD.read_text(encoding="utf-8"))
    tex = r"""\documentclass[11pt]{article}
\usepackage[margin=2.2cm]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage[spanish]{babel}
\usepackage{amsmath}
\usepackage{tabularx}
\usepackage{booktabs}
\usepackage{listings}
\usepackage{hyperref}
\lstset{basicstyle=\ttfamily\small,breaklines=true,columns=fullflexible,frame=single}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0.45em}
\begin{document}
""" + body + "\n\\end{document}\n"
    TEX.write_text(tex, encoding="utf-8")
    subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", TEX.name],
        cwd=ROOT,
        check=True,
    )


if __name__ == "__main__":
    main()
