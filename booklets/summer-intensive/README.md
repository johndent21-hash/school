# Summer Intensive: Ready for Year 9 Advanced

A six-week holiday course for a Year 8 student moving into Year 9 Advanced (NSW Mathematics K–10 Syllabus, 2022).
It is three A4 PDFs:

- **Workbook**: a cover, then six weeks of 100 questions. Each week has ten topic blocks (A–J) in a different order, plus four challenge questions, and ends with a short answer key.
- **Help Booklet**: one section per block, with key ideas, rules, common mistakes, a worked example, a fill-the-gaps example and quick checks.
- **Worked Solutions**: full working for every question.

Block G (factorising) is common factors only, up to a negative HCF.

## Build

```bash
npm install                      # KaTeX
python3 tools/julia.py           # Julia-set banners and covers -> assets/
python3 tools/strips.py          # running-header strips for the Worked Solutions -> assets/
python3 content/build_data.py    # questions and Help sections -> data/book.json (add --proof while incomplete)
python3 tools/verify.py          # checks every answer and worked-solution line with sympy
node build.js proof              # style proof -> out/Style_Proof.pdf
```

Needs Python 3 with numpy, Pillow, sympy and antlr4-python3-runtime 4.11 (for sympy's LaTeX parser),
Node 18+ with Playwright and Chromium, and poppler-utils (`pdfseparate`, `pdfunite`).

## Where things are

- `content/qlib.py`: the `Q(...)` question record and its answer checks.
- `content/blocks/a.py` … `j.py`: each block's questions, week by week.
- `content/help/help_a.py` … `help_j.py`: the Help Booklet sections.
- `content/build_data.py`: block titles and NESA outcomes, the week order (a balanced Latin square), and the week themes.
- `lib/`: HTML builders, KaTeX helpers, theme CSS, week palettes, and the paginator. The paginator runs in the browser and also checks the layout.
- `tools/julia.py`: the artwork. `tools/verify.py`: the answer checks.
