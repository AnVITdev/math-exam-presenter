"""Automated presentation & rigor grading test suite for MI1141 solutions.

Grades weekly solution markdown files (LoiGiai_TuanXX.md) on a 100-point scale
across 5 dimensions:
1. Structure & Completeness (25 pts)
2. LaTeX Validity & Notation (20 pts)
3. Mathematical Rigor & Pedagogical Reasoning (25 pts)
4. Self-Verification & Original Answer Cross-Check (20 pts)
5. Exam-Ready Detail & Clarity (10 pts)
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path


REQUIRED_SECTIONS = [
    ("Problem / Đề bài", r"\*\*(?:Problem|Đề bài):\*\*"),
    ("Analysis & Method", r"\*\*(?:Analysis\s*&\s*Method|Phân tích\s*&\s*Phương pháp):\*\*"),
    ("Solution", r"\*\*(?:Solution|Lời giải chi tiết|Lời giải):\*\*"),
    ("Conclusion", r"\*\*(?:Conclusion|Kết luận):\*\*"),
    ("Verification & Answer Key", r"\*\*(?:Verification\s*&\s*Answer Key|Kiểm tra\s*&\s*Đối chiếu đáp án gốc):\*\*"),
]

RIGOR_KEYWORDS = [
    "since",
    "because",
    "therefore",
    "thus",
    "hence",
    "implies",
    "iff",
    "case",
    "domain",
    "condition",
    "for all",
    "exists",
    "vì",
    "do",
    "nên",
    "suy ra",
    "tương đương",
    "vậy",
    "điều kiện",
    "trường hợp",
    "với mọi",
    "tồn tại",
    "kiểm tra",
    "định nghĩa",
    r"\implies",
    r"\iff",
    "=>",
    "<=>",
]


@dataclass
class QuestionReport:
    title: str
    missing_sections: list[str] = field(default_factory=list)
    word_count: int = 0
    has_rigor_reasoning: bool = False
    has_self_check: bool = False
    has_answer_match: bool = False


@dataclass
class FileReport:
    path: Path
    total_questions: int
    expected_questions: int | None
    latex_issues: list[str]
    question_reports: list[QuestionReport]
    scores: dict[str, float]

    @property
    def total_score(self) -> float:
        return round(sum(self.scores.values()), 2)

    @property
    def grade_label(self) -> str:
        s = self.total_score
        if s >= 90:
            return "XUẤT SẮC (Chuẩn thi)"
        if s >= 75:
            return "ĐẠT"
        return "CHƯA ĐẠT"


def split_questions(text: str) -> list[tuple[str, str]]:
    """Split markdown into (question_title, body) pairs by '## Problem ...' or '## Câu ...' headers."""
    pattern = re.compile(r"^##\s+((?:Problem|Câu)\s+\d+[^\n]*)$", re.MULTILINE)
    matches = list(pattern.finditer(text))
    questions: list[tuple[str, str]] = []
    for idx, match in enumerate(matches):
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        questions.append((match.group(1).strip(), text[start:end].strip()))
    return questions


def check_latex_balance(text: str) -> list[str]:
    """Check balanced display/inline math delimiters and LaTeX environments."""
    issues: list[str] = []

    # Strip escaped dollar signs before counting
    cleaned = text.replace(r"\$", "")

    # Count display math $$...$$
    display_count = len(re.findall(r"\$\$", cleaned))
    if display_count % 2 != 0:
        issues.append(f"Số lượng dấu '$$' không chẵn ({display_count}).")

    # Remove $$...$$ blocks before checking single $
    no_display = re.sub(r"\$\$.*?\$\$", "", cleaned, flags=re.DOTALL)
    # Remove inline code spans `...`
    no_code = re.sub(r"`[^`]*`", "", no_display)
    single_dollars = re.findall(r"(?<!\\)\$", no_code)
    if len(single_dollars) % 2 != 0:
        issues.append(f"Số lượng dấu '$' nội dòng không chẵn ({len(single_dollars)}).")

    # Check \begin{env} and \end{env} balance
    begins = re.findall(r"\\begin\{([a-zA-Z0-9_*]+)\}", text)
    ends = re.findall(r"\\end\{([a-zA-Z0-9_*]+)\}", text)
    if len(begins) != len(ends):
        issues.append(
            f"Lệch số lượng \\begin ({len(begins)}) và \\end ({len(ends)})."
        )
    else:
        stack: list[str] = []
        for token in re.finditer(r"\\(begin|end)\{([a-zA-Z0-9_*]+)\}", text):
            kind, env = token.group(1), token.group(2)
            if kind == "begin":
                stack.append(env)
            elif not stack or stack[-1] != env:
                issues.append(f"Môi trường LaTeX lồng sai: \\end{{{env}}}.")
                break
            else:
                stack.pop()

    # Check \left and \right balance inside math
    left_count = len(re.findall(r"\\left[\(\[\{\|\\.]", text))
    right_count = len(re.findall(r"\\right[\)\]\}\|\\.]", text))
    if left_count != right_count:
        issues.append(f"Lệch \\left ({left_count}) và \\right ({right_count}).")

    return issues


def grade_file(path: Path, expected_questions: int | None = None) -> FileReport:
    """Grade a single weekly solution markdown file."""
    text = path.read_text(encoding="utf-8")
    questions = split_questions(text)
    latex_issues = check_latex_balance(text)

    q_reports: list[QuestionReport] = []
    for title, body in questions:
        missing = [
            label
            for label, pat in REQUIRED_SECTIONS
            if not re.search(pat, body, flags=re.IGNORECASE)
        ]
        words = len(re.findall(r"\S+", body))
        lower_body = body.lower()
        rigor_hits = sum(1 for kw in RIGOR_KEYWORDS if kw in lower_body)
        has_self_check = "tự kiểm tra" in lower_body or "kiểm tra:" in lower_body
        has_answer_match = (
            "khớp đáp án gốc" in lower_body or "đáp số file gốc" in lower_body
        )

        q_reports.append(
            QuestionReport(
                title=title,
                missing_sections=missing,
                word_count=words,
                has_rigor_reasoning=rigor_hits >= 3,
                has_self_check=has_self_check,
                has_answer_match=has_answer_match,
            )
        )

    n = len(q_reports)
    if n == 0:
        scores = {
            "1_structure": 0.0,
            "2_latex": 0.0,
            "3_rigor": 0.0,
            "4_verification": 0.0,
            "5_detail": 0.0,
        }
        return FileReport(path, 0, expected_questions, latex_issues, q_reports, scores)

    # 1. Structure & Completeness (25 pts)
    if expected_questions and expected_questions > 0:
        count_ratio = min(1.0, n / expected_questions)
    else:
        count_ratio = 1.0
    section_ratios = [
        (len(REQUIRED_SECTIONS) - len(q.missing_sections)) / len(REQUIRED_SECTIONS)
        for q in q_reports
    ]
    structure_score = 10.0 * count_ratio + 15.0 * (sum(section_ratios) / n)

    # 2. LaTeX Validity & Notation (20 pts)
    latex_penalty = min(20.0, len(latex_issues) * 5.0)
    latex_score = 20.0 - latex_penalty

    # 3. Mathematical Rigor (25 pts)
    rigor_ratio = sum(1 for q in q_reports if q.has_rigor_reasoning) / n
    rigor_score = 25.0 * rigor_ratio

    # 4. Self-Verification & Original Answer Cross-Check (20 pts)
    self_check_ratio = sum(1 for q in q_reports if q.has_self_check) / n
    match_ratio = sum(1 for q in q_reports if q.has_answer_match) / n
    verification_score = 10.0 * self_check_ratio + 10.0 * match_ratio

    # 5. Detail & Clarity (10 pts): >= 45 tokens per question on average
    detail_ratio = sum(1 for q in q_reports if q.word_count >= 45) / n
    detail_score = 10.0 * detail_ratio

    scores = {
        "1_structure": round(structure_score, 2),
        "2_latex": round(latex_score, 2),
        "3_rigor": round(rigor_score, 2),
        "4_verification": round(verification_score, 2),
        "5_detail": round(detail_score, 2),
    }

    return FileReport(
        path=path,
        total_questions=n,
        expected_questions=expected_questions,
        latex_issues=latex_issues,
        question_reports=q_reports,
        scores=scores,
    )


def print_report(report: FileReport) -> None:
    """Print human-readable grading summary for one file."""
    exp = f"/{report.expected_questions}" if report.expected_questions else ""
    print(f"=== {report.path.name} ===")
    print(
        f"Tổng điểm: {report.total_score}/100 -> {report.grade_label} "
        f"(Số câu: {report.total_questions}{exp})"
    )
    print(
        f"  - Cấu trúc & Đầy đủ : {report.scores['1_structure']}/25\n"
        f"  - LaTeX & Ký hiệu   : {report.scores['2_latex']}/20\n"
        f"  - Lập luận chặt chẽ : {report.scores['3_rigor']}/25\n"
        f"  - Kiểm tra & Đối chiếu: {report.scores['4_verification']}/20\n"
        f"  - Độ chi tiết       : {report.scores['5_detail']}/10"
    )
    if report.latex_issues:
        print("  [!] Lỗi LaTeX:")
        for issue in report.latex_issues:
            print(f"      * {issue}")
    for q in report.question_reports:
        problems: list[str] = []
        if q.missing_sections:
            problems.append(f"thiếu {', '.join(q.missing_sections)}")
        if not q.has_rigor_reasoning:
            problems.append("ít từ nối lập luận")
        if not q.has_self_check:
            problems.append("thiếu tự kiểm tra")
        if not q.has_answer_match:
            problems.append("thiếu đối chiếu đáp án gốc")
        if q.word_count < 45:
            problems.append(f"quá ngắn ({q.word_count} tokens)")
        if problems:
            print(f"  [!] {q.title}: {'; '.join(problems)}")
    print()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Grade MI1141 weekly solution markdown files."
    )
    parser.add_argument(
        "paths",
        nargs="+",
        help="Markdown file(s) to grade (e.g., LoiGiai_Tuan02.md).",
    )
    parser.add_argument(
        "--expected-questions",
        type=int,
        default=None,
        help="Expected number of questions per file (optional).",
    )
    parser.add_argument(
        "--min-score",
        type=float,
        default=90.0,
        help="Minimum passing score (default: 90.0).",
    )
    args = parser.parse_args()

    all_passed = True
    for raw_path in args.paths:
        p = Path(raw_path)
        if not p.exists():
            print(f"[ERROR] Không tìm thấy file: {p}", file=sys.stderr)
            all_passed = False
            continue
        report = grade_file(p, expected_questions=args.expected_questions)
        print_report(report)
        if report.total_score < args.min_score:
            all_passed = False

    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
