---
name: math-exam-presenter
description: >-
  Solve and present university-level mathematics exercises (Linear Algebra,
  Calculus, Probability & Statistics, Differential Equations, Discrete Math)
  in a concise, exam-ready style. Integrates a Test-First presentation rubric,
  scratchpad & SymPy/NumPy verification, answer-key cross-checking, and
  XeLaTeX PDF compilation with clickable Table of Contents and PDF Bookmarks.
  Use when asked to solve problem sets, format exam solutions, grade solution
  rigor, or compile bookmarked math PDFs.
---

# Math Exam Presenter

A structured 5-step workflow for producing **concise, rigorous, exam-ready mathematics solutions** and **bookmarked XeLaTeX PDFs**:

**Test-First → Scratchpad & Verification → Exam-Ready Solution → Automated Grading → Bookmarked PDF**

---

## 5-Step Workflow

### Step 1: Scope & Test-First Setup
1. Clarify the exact scope (full problem set, specific chapter/week, or from Exercise $N$ onwards).
2. Read [references/grading-rubric.md](references/grading-rubric.md) before solving to align with the 100-point presentation & rigor criteria.
3. Prepare `scripts/grade_presentation.py` to validate the generated Markdown solutions.

### Step 2: Scratchpad & Independent Verification
- Use an internal scratchpad or a Python script (`sympy` / `numpy` / `scipy`) **before** writing the final solution to:
  - Verify arithmetic, derivatives, integrals, limits, matrices, determinants, eigenvalues, probabilities, etc.
  - Check edge cases: domain restrictions, denominators $\ne 0$, boundary endpoints, degenerate/singular cases ($\det = 0$), empty sets $\varnothing$.
  - Cross-check against the source answer key (if provided).
- **Strict rule:** Never leave scratchpad thoughts or trial-and-error monologues in the final output.

### Step 3: Exam-Ready Solution (Concise & Direct)
**Core principle:** Write as if sitting a timed written exam — **sharp, direct, and free of filler**.
1. **Apply standard definitions and properties directly:** Do not over-explain textbook basics (e.g., interval operations, standard derivative/integral rules, Moivre's formula, triangle inequality, $(AB)^t = B^tA^t$, L'Hôpital's rule, Bayes' theorem). State and apply them directly.
2. **Prove only non-trivial lemmas or explicit proof requests:** Write full proofs only when the problem asks *"Prove that..."* or when a non-standard intermediate lemma is required.
3. **Prefer symbolic chains over wordy prose:** Use $\implies$, $\iff$, and annotated arrows ($\xrightarrow{h_2 - 2h_1}$) instead of repeating lead-in sentences.
4. **Keep essential rigor:** Always state domains, parameter cases, and both directions ($\subset$ and $\supset$, or necessary & sufficient) where required.

#### Standard Per-Problem Template (Markdown)
```markdown
## Problem X (Level Y)

**Problem:** [Exact problem statement]

**Analysis & Method:**
- [1–2 concise lines: problem type, key tool/theorem, edge-case note]

**Solution:**
[Concise, exam-ready mathematical steps]

**Conclusion:** [Final answer clearly stated]

**Verification & Answer Key:**
- *Self-check:* [Boundary test / reverse substitution / SymPy check]
- *Source answer:* `[...]` → **Matches source answer.**
```

### Step 4: Automated Grading & Cross-Check
1. Run the presentation test suite:
   ```bash
   python scripts/grade_presentation.py Solutions_Ch02.md --expected-questions <N>
   ```
2. Target $\ge 90/100$, zero LaTeX delimiter/environment errors, and 100% match with the source answer key.

### Step 5: Compile Bookmarked PDF (`xelatex`)
When asked to produce a unified or chapter-specific PDF:
1. Use [references/latex-pdf-template.tex](references/latex-pdf-template.tex) with `xelatex` (`fontspec`, `amsmath,amssymb,amsthm`, `fancyhdr`, `hyperref`, `bookmark`).
2. **Ensure clickable Table of Contents & PDF sidebar Bookmarks:**
   - Load `hyperref` and `bookmark`:
     ```latex
     \usepackage[unicode,pdfencoding=auto,bookmarks=true,bookmarksnumbered=true,bookmarksopen=true,colorlinks=true,linkcolor=blue!60!black,urlcolor=blue!60!black]{hyperref}
     \usepackage{bookmark}
     ```
   - Use `\section[Short Bookmark Title]{Full Section Title}` for chapters/weeks.
   - Use `\phantomsection\subsection*{Problem X}\addcontentsline{toc}{subsection}{Problem X}` so clicking any bookmark jumps directly to that problem.
3. **Compile twice** with `xelatex -interaction=nonstopmode`:
   ```bash
   xelatex -interaction=nonstopmode Solutions.tex
   xelatex -interaction=nonstopmode Solutions.tex
   ```
4. **Verify PDF output** (page count & bookmark entries):
   ```bash
   python scripts/verify_pdf_bookmarks.py Solutions.pdf --min-bookmarks 10
   ```
5. Clean up auxiliary files (`.aux`, `.log`, `.out`, `.toc`).

---

## Included Resources
- 100-point grading rubric: [references/grading-rubric.md](references/grading-rubric.md)
- Bookmarked XeLaTeX template: [references/latex-pdf-template.tex](references/latex-pdf-template.tex)
- Markdown presentation grader: [scripts/grade_presentation.py](scripts/grade_presentation.py)
- PDF page & bookmark verifier: [scripts/verify_pdf_bookmarks.py](scripts/verify_pdf_bookmarks.py)
- Evaluation scenarios: [evals/evals.json](evals/evals.json)
