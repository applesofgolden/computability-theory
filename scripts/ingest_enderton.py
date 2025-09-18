from __future__ import annotations
import re
from pathlib import Path
from typing import List, Dict, Tuple

# Optional dependency: pypdf
try:
    from pypdf import PdfReader  # type: ignore
except Exception as e:
    PdfReader = None  # Will error later with clear message

COURSE_DIR = Path(__file__).resolve().parents[1]
PDF_PATH = COURSE_DIR / "Computability Theory by Herbert Enderton.pdf"

MODULE_FILES = {
    "module-1-historical-foundations.md": {
        "title": "Module 1",
        "keywords": [
            "Hilbert", "Entscheidungsproblem", "effective", "Skolem", "Ackermann", "primitive recursive"
        ],
        "paraphrase": (
            "In Enderton's treatment, the pre-history of computability centers on the push to make ‘effective method’ precise. "
            "Hilbert's program framed the ambition: formalize all of mathematics and secure its consistency by finitary reasoning. "
            "Enderton emphasizes how the informal practices of calculation—finite descriptions, stepwise determinacy, and eventual termination—demand a mathematical explication if one is to prove impossibility results. "
            "Primitive recursion captures much of everyday arithmetic but, as the Ackermann function shows, not everything effectively computable. "
            "Gödel’s arithmetization then supplies a bridge between syntax and arithmetic, making the next breakthroughs possible."
        ),
        "bullets": [
            "Formalization as a response to paradox: precise syntax, axioms, and mechanical proof-checking.",
            "Finitary standpoint stresses primitive recursion, induction on N, and avoidance of actual infinity.",
            "Entscheidungsproblem motivates an exact boundary between effective and non‑effective methods.",
            "Primitive recursion provides a robust class of total functions (closure under composition/recursion).",
            "Ackermann’s construction demonstrates limits of primitive recursion without denying effectiveness.",
            "Arithmetization of syntax (Gödel) readies mathematics to talk about its own procedures."
        ],
    },
    "module-2-turing-machines.md": {
        "title": "Module 2",
        "keywords": [
            "Turing machine", "universal", "halting", "decidable", "configuration", "simulation"
        ],
        "paraphrase": (
            "Enderton presents Turing’s analysis as a reduction of effective procedures to a minimal mechanical model. "
            "The tape, head, and finite control jointly capture ‘paper‑and‑pencil’ calculation. "
            "A universal machine shows that procedures can be encoded as data, enabling diagonal arguments. "
            "From there, the halting problem exhibits a canonical limit: some questions about computations are undecidable."
        ),
        "bullets": [
            "Configurations encode instantaneous machine states; transition rules drive deterministic steps.",
            "Encodings (Gödel-style) represent machines and inputs as finite strings or numbers.",
            "Universality: one machine simulates any other via its description; basis for stored‑program idea.",
            "Halting problem proof by contradiction/diagonalization: no total decider for arbitrary programs.",
            "Decidable vs. recognizable languages: total halting vs. partial acceptance.",
            "Variations (multi‑tape, nondeterministic) preserve computability power though not efficiency."
        ],
    },
    "module-3-recursive-functions.md": {
        "title": "Module 3",
        "keywords": [
            "primitive recursive", "general recursive", "minimization", "mu-operator", "Kleene", "Ackermann"
        ],
        "paraphrase": (
            "Enderton develops recursion theory as a function‑theoretic counterpart to Turing machines. "
            "Primitive recursion organizes a wide class of total, well‑behaved functions, while unbounded minimization (μ) unlocks partiality and full computational power. "
            "Kleene’s normal form and s‑m‑n theorem establish a calculus of programs and indices, explaining self‑reference and parameterization."
        ),
        "bullets": [
            "Basic building blocks: zero, successor, projections; closure under composition and primitive recursion.",
            "Ackermann function as a canonical non‑primitive recursive but computable example.",
            "μ‑operator introduces search and potential non‑termination: partial recursive functions.",
            "Equivalence with Turing computability via effective encodings of configurations and steps.",
            "Kleene normal form: every partial recursive function has a uniform representation U(μy T(e,x,y)).",
            "s‑m‑n theorem formalizes ‘currying’/specialization, treating code as manipulable data."
        ],
    },
    "module-4-church-turing-thesis.md": {
        "title": "Module 4",
        "keywords": [
            "Church-Turing", "lambda calculus", "lambda-definable", "equivalence", "thesis", "recursive"
        ],
        "paraphrase": (
            "In Enderton’s narrative, the convergence of three frameworks—Turing machines, general recursion, and lambda calculus—provides striking evidence for the Church‑Turing thesis. "
            "Though not a theorem (the informal term ‘effective’ resists formal definition), the persistent equivalence across robust model variations makes the thesis compelling."
        ),
        "bullets": [
            "Church’s lambda calculus: higher‑order function abstraction and reduction as computation.",
            "Lambda‑definable, partial recursive, and Turing‑computable align extensionally.",
            "Proofs of equivalence rely on systematic encodings between models.",
            "Robustness: many extensions/variants preserve the same computability boundary.",
            "Philosophical import: thesis links informal practice to precise mathematics without circularity."
        ],
    },
    "module-5-godel-contributions.md": {
        "title": "Module 5",
        "keywords": [
            "Godel", "arithmetization", "Godel numbering", "incompleteness", "provable", "proof predicate"
        ],
        "paraphrase": (
            "Enderton highlights Gödel’s arithmetization as the decisive move: syntax becomes arithmetic, enabling formal self‑reference. "
            "The incompleteness theorems reveal intrinsic limits on derivability and, read computationally, foreshadow undecidability results like Halting."
        ),
        "bullets": [
            "Gödel numbering makes formulas/proofs effectively encodable and decodable.",
            "Key predicates (Proof, Subst) are primitive recursive—mechanically checkable.",
            "First incompleteness: true but unprovable sentences in any sufficiently strong, consistent system.",
            "Second incompleteness: no such system proves its own consistency.",
            "Computational reading: provability set is r.e. but not decidable; aligns with halting phenomena."
        ],
    },
    "module-6-advanced-topics.md": {
        "title": "Module 6",
        "keywords": [
            "Kolmogorov", "Chaitin", "Omega", "Turing degree", "reducibility", "priority"
        ],
        "paraphrase": (
            "Enderton connects classical computability with modern threads: algorithmic information, degree theory, and logical strength. "
            "Kolmogorov complexity reframes randomness via shortest descriptions; Chaitin’s Ω crystallizes incompressibility and uncomputability. "
            "Degree theory and priority methods chart fine gradations of unsolvability beyond the halting problem."
        ),
        "bullets": [
            "K(x): length of the shortest program outputting x on a fixed universal machine (machine‑invariant up to constant).",
            "Most strings are incompressible; K is uncomputable (diagonal/berry paradox style).",
            "Ω encodes halting probability; its bits carry irreducible information.",
            "Turing reducibility and jumps organize unsolvability into degrees and hierarchies.",
            "Priority constructions separate r.e. degrees (solution to Post’s problem)."
        ],
    },
}

BEGIN_MARK = "<!-- BEGIN ENDERTON ADDITIONS -->"
END_MARK = "<!-- END ENDERTON ADDITIONS -->"


def load_pdf_sentences(pdf_path: Path) -> List[Tuple[int, str]]:
    if PdfReader is None:
        raise RuntimeError("pypdf not installed. Please install 'pypdf' and re-run.")
    reader = PdfReader(str(pdf_path))
    pages: List[Tuple[int, str]] = []
    for i, page in enumerate(reader.pages, start=1):
        try:
            text = page.extract_text() or ""
        except Exception:
            text = ""
        # Normalize whitespace
        text = re.sub(r"\s+", " ", text).strip()
        pages.append((i, text))
    # Split to sentences with page numbers retained
    sentences: List[Tuple[int, str]] = []
    for pno, ptxt in pages:
        # crude sentence split
        for sent in re.split(r"(?<=[.!?])\s+", ptxt):
            s = sent.strip()
            if 40 <= len(s) <= 240:
                sentences.append((pno, s))
    return sentences


def find_quotes(sentences: List[Tuple[int, str]], keywords: List[str], max_quotes: int = 6) -> List[Tuple[int, str]]:
    found: List[Tuple[int, str]] = []
    seen_text: set[str] = set()
    kw_re = re.compile("|".join([re.escape(k) for k in keywords]), re.IGNORECASE)
    for pno, s in sentences:
        if kw_re.search(s):
            norm = s.lower()
            if norm not in seen_text:
                seen_text.add(norm)
                found.append((pno, s))
                if len(found) >= max_quotes:
                    break
    return found


def render_block(module: Dict) -> str:
    lines: List[str] = []
    lines.append(BEGIN_MARK)
    lines.append("")
    lines.append("## Enderton: Paraphrased Notes")
    lines.append("")
    lines.append(module["paraphrase"])  # one paragraph
    lines.append("")
    lines.append("### Key points (paraphrased)")
    for b in module["bullets"]:
        lines.append(f"- {b}")
    lines.append("")
    lines.append("### Selected quotations (Enderton)")
    lines.append("(Short, illustrative lines with page citations.)")
    # Quotes inserted later by caller
    lines.append("")
    lines.append("### Reference")
    lines.append("Enderton, H. Computability Theory. [Course text PDF].")
    lines.append("")
    lines.append(END_MARK)
    lines.append("")
    return "\n".join(lines)


def upsert_block(path: Path, new_block: str, quotes: List[Tuple[int, str]]) -> None:
    original = path.read_text(encoding="utf-8")
    # Insert quotes into block
    q_lines = [f"> “{q}” (Enderton, p. {p})" for (p, q) in quotes]
    block_with_quotes = new_block.replace(
        "### Selected quotations (Enderton)\n(Short, illustrative lines with page citations.)",
        "### Selected quotations (Enderton)\n" + "\n".join(q_lines) if q_lines else "### Selected quotations (Enderton)\n(Short, illustrative lines with page citations.)\n> _No short quotations were automatically matched; consider adding one manually._"
    )

    if BEGIN_MARK in original and END_MARK in original:
        # Replace existing block
        new_text = re.sub(
            re.escape(BEGIN_MARK) + r"[\s\S]*?" + re.escape(END_MARK),
            block_with_quotes.strip(),
            original,
            count=1,
        )
    else:
        # Append
        new_text = original.rstrip() + "\n\n" + block_with_quotes
    path.write_text(new_text, encoding="utf-8")


def main():
    if not PDF_PATH.exists():
        raise FileNotFoundError(f"PDF not found at: {PDF_PATH}")
    sentences = load_pdf_sentences(PDF_PATH)

    for filename, meta in MODULE_FILES.items():
        file_path = COURSE_DIR / filename
        if not file_path.exists():
            print(f"[warn] Missing module file: {file_path}")
            continue
        block = render_block(meta)
        quotes = find_quotes(sentences, meta["keywords"], max_quotes=6)
        upsert_block(file_path, block, quotes)
        print(f"[ok] Updated {filename} with Enderton additions ({len(quotes)} quotes)")


if __name__ == "__main__":
    main()

