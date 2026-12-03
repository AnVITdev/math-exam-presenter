# Math Exam Presenter

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![XeLaTeX](https://img.shields.io/badge/LaTeX-XeLaTeX-008080?logo=latex&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Scope](https://img.shields.io/badge/Math-Algebra%20%7C%20Calculus%20%7C%20Probability-orange)

> **An AI Agent Skill for solving, verifying, grading, and compiling university-level mathematics problem sets into concise, exam-ready XeLaTeX PDFs with clickable Table of Contents and PDF Bookmarks.**

---

## Key Features

1. **Test-First Presentation:** Define and run a 100-point automated rubric (`scripts/grade_presentation.py` + `references/grading-rubric.md`) checking structure, LaTeX balance, mathematical rigor, and answer-key alignment.
2. **Scratchpad & Independent Verification:** Verify calculations, edge cases, and singular/boundary conditions using `SymPy` / `NumPy` before writing the final solution—with zero leftover scratchpad text.
3. **Exam-Ready Conciseness (No Filler):**
   - Apply standard definitions and textbook properties directly.
   - Reserve full proofs for lemmas and explicit *"Prove that..."* problems.
   - Prefer clean symbolic chains ($\implies$, $\iff$, annotated row-reduction arrows) over wordy prose.
4. **Bookmarked XeLaTeX PDFs:**
   - Typeset with `Times New Roman`, `amsmath/amssymb`, and `fancyhdr`.
   - Clickable Table of Contents (`\tableofcontents`) and sidebar **PDF Bookmarks** (`hyperref` + `bookmark` + `\phantomsection`) so readers can jump straight to any chapter or problem.

---

## Visual Demos

### Calculus — Bookmarked PDF with Scratchpad & Exam-Ready Solution
![Calculus Bookmarked PDF Demo](assets/demo-calculus-bookmarks.jpg)

### Linear Algebra — Bookmarked PDF with Concise Exam-Ready Solution
![Linear Algebra Bookmarked PDF Demo](assets/demo-algebra-bookmarks.jpg)

---

## 5-Step Workflow

```text
[1. Scope & Test-First Rubric]
        │
        ▼
[2. Scratchpad & SymPy/NumPy Verification + Edge Cases]
        │
        ▼
[3. Concise, Exam-Ready Solution (Direct & Rigorous)]
        │
        ▼
[4. Automated Grading (≥ 90/100) & Answer-Key Cross-Check]
        │
        ▼
[5. 2-Pass XeLaTeX Build → Bookmarked PDF → verify_pdf_bookmarks.py]
```

---

## Writing Style: Before vs. After

| Aspect | Wordy (Avoid) | Exam-Ready (Target) |
| :--- | :--- | :--- |
| **Sets / Intervals** | Multiple bullets explaining how each endpoint behaves in union/difference. | Direct chain: $A \cup B = [-1; 7] \implies (A \cup B) \setminus C = [-1; 2] \cup [5; 7]$. |
| **Matrices / Determinants** | Separate sentence + separate matrix for every elementary row operation. | Chained arrows: $\xrightarrow{h_2 - 2h_1} \dots \xrightarrow{h_3 - h_2} \dots$ |
| **Standard Properties** | Re-proving $(AB)^t = B^tA^t$, L'Hôpital's rule, or Grassmann's formula inline. | Apply standard properties directly; prove only **lemmas** or explicit proof tasks. |

---

## Sample Output

> **Problem:** Find $m$ such that $A = \begin{pmatrix} 3m + 2 & 1 & 1 \\ 1 & 3m + 2 & 1 \\ 1 & 1 & 3m + 2 \end{pmatrix}$ is singular.
>
> **Solution:** Let $a = 3m + 2$. Adding $c_2, c_3$ to $c_1$, then subtracting $h_1$ from $h_2, h_3$:
> $$\det A = (a + 2)\begin{vmatrix} 1 & 1 & 1 \\ 1 & a & 1 \\ 1 & 1 & a \end{vmatrix} = (a + 2)\begin{vmatrix} 1 & 1 & 1 \\ 0 & a - 1 & 0 \\ 0 & 0 & a - 1 \end{vmatrix} = (a + 2)(a - 1)^2 = (3m + 4)(3m + 1)^2.$$
> $A$ is singular $\iff \det A = 0 \iff m = -\dfrac{4}{3}$ or $m = -\dfrac{1}{3}$.

---

## Repository Structure

```text
math-exam-presenter/
├── SKILL.md                          # Core instructions for the AI Agent
├── README.md                         # Project overview (GitHub)
├── evals/
│   └── evals.json                    # Evaluation prompts & expected outputs
├── references/
│   ├── grading-rubric.md             # 100-point presentation & rigor rubric
│   └── latex-pdf-template.tex        # XeLaTeX template with hyperref + bookmark
└── scripts/
    ├── grade_presentation.py         # Automated Markdown solution grader (EN/VI)
    └── verify_pdf_bookmarks.py       # PDF page count & bookmark outline verifier
```

---

## Installation & Usage

### 1. Install as an Agent Skill
Copy this folder into your agent's skills directory:
- **Project-level:** `<workspace>/.agents/skills/math-exam-presenter/`
- **Global:** `~/.gemini/config/skills/math-exam-presenter/`

### 2. Grade Markdown Solutions
```bash
python scripts/grade_presentation.py Solutions_Ch02.md --expected-questions 9 --min-score 90
```

### 3. Compile & Verify Bookmarked PDF
Requires `xelatex` (MiKTeX or TeX Live):
```bash
xelatex -interaction=nonstopmode Solutions.tex
xelatex -interaction=nonstopmode Solutions.tex
python scripts/verify_pdf_bookmarks.py Solutions.pdf --min-bookmarks 10
```

---

## License
Released under the **MIT License**.
