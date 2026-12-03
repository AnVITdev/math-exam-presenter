# Mathematics Exam Presentation & Rigor Rubric (100 Points)

Designed for university-level mathematics exams (Linear Algebra, Calculus, Probability & Statistics, Differential Equations, Discrete Math).

## 1. Structure & Completeness (25 pts)
- **Complete coverage (10 pts):** 100% of problems in the requested scope (full set, chapter, or from Problem $N$ onwards) are solved.
- **5 standard sections per problem (15 pts):** `Problem`, `Analysis & Method`, `Solution`, `Conclusion`, `Verification & Answer Key`.

## 2. Mathematical Notation & LaTeX Validity (20 pts)
- **Balanced LaTeX syntax (10 pts):** No unmatched `$`, `$$`, `\begin{...}`/`\end{...}`, or `\left`/`\right`.
- **Standard notation (10 pts):** Proper use of intervals, sets (`\setminus`, `\varnothing`), matrices (`pmatrix`/`vmatrix`), calculus operators (`\lim`, `\int`, `\partial`), and number fields (`\mathbb{R}, \mathbb{C}, \mathbb{Q}, \mathbb{Z}`).

## 3. Mathematical Rigor & Exam-Ready Conciseness (25 pts)
- **Concise, direct reasoning (10 pts):** Clear logical connectors ($\implies, \iff$, *Since, Therefore, Thus*). Standard definitions and theorems are applied directly without wordy textbook repetition; full proofs are reserved for lemmas and explicit *"Prove that..."* problems.
- **Conditions & edge cases (15 pts):**
  - Domains, non-zero denominators, square-root/log arguments, closed vs. open endpoints.
  - Parameter discussions (e.g., $\det \ne 0$ vs. $\det = 0$, singular/degenerate cases, convergence boundaries).
  - Two-way arguments ($\subset$ and $\supset$, or necessary & sufficient) where applicable.

## 4. Self-Verification & Answer Key Cross-Check (20 pts)
- **Independent self-check (10 pts):** Boundary test, reverse substitution, or symbolic/numeric check (`SymPy`/`NumPy`).
- **Source answer-key match (10 pts):** Explicitly states the source answer and confirms 100% agreement, with zero leftover scratchpad text.

## 5. Clean Formatting & Bookmarked PDF (10 pts)
- Clear sub-part separation (`1, 2, ...` or `A–F`), length proportional to exam time.
- When compiled to PDF: 2-pass `xelatex` build with zero errors, clickable Table of Contents, and working PDF sidebar Bookmarks (`hyperref` + `bookmark`).

## Grading Thresholds
- **90 – 100 pts:** Excellent (Exam-ready, full-credit standard)
- **75 – 89 pts:** Pass (Good presentation, minor verification gaps)
- **< 75 pts:** Needs revision (Fix LaTeX errors, missing cases, or answer mismatches)
