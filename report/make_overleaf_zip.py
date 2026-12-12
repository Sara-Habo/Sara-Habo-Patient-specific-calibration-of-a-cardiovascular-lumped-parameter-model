"""Pack the reports into one zip for Overleaf (New Project -> Upload Project).

Run from the repository root:

    python report/make_overleaf_zip.py

Writes report/build/overleaf.zip (git-ignored). Locally, each report's latexmkrc points BibTeX at
the shared report/refs.bib; Overleaf ignores a latexmkrc outside the project root, so the zip puts
a copy of refs.bib next to every main.tex. It also keeps the repository layout (report/<name>/ and
results/), so \\graphicspath{{../../results/}} still finds the figures. On Overleaf, set
Menu -> Main document to report/<name>/main.tex.

refs.bib in report/ stays the master copy: bring Overleaf edits back with the diff shown first.
"""

import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
REPORT = REPO / "report"
RESULTS = REPO / "results"
OUT = REPORT / "build" / "overleaf.zip"

# local build settings and output that Overleaf does not need
SKIP_NAMES = {"latexmkrc", "build"}
SKIP_SUFFIXES = {".aux", ".log", ".out", ".bbl", ".blg", ".fls", ".fdb_latexmk", ".synctex.gz"}


def wanted(path: Path) -> bool:
    """True for files that belong in the Overleaf project."""
    if any(part in SKIP_NAMES or part.startswith(".") for part in path.parts):
        return False
    return not any(path.name.endswith(s) for s in SKIP_SUFFIXES)


def main() -> None:
    bib = REPORT / "refs.bib"
    reports = sorted(d for d in REPORT.iterdir() if (d / "main.tex").is_file())
    OUT.parent.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for d in reports:
            for f in sorted(d.rglob("*")):
                rel = f.relative_to(REPO)
                if f.is_file() and wanted(f.relative_to(d)):
                    z.write(f, rel.as_posix())
            z.write(bib, f"report/{d.name}/refs.bib")
        if RESULTS.is_dir():
            for f in sorted(RESULTS.rglob("*")):
                if f.is_file() and wanted(f.relative_to(RESULTS)):
                    z.write(f, f.relative_to(REPO).as_posix())

    with zipfile.ZipFile(OUT) as z:
        names = z.namelist()
    print(f"wrote {OUT.relative_to(REPO).as_posix()} ({len(names)} files)")
    for n in names:
        print("  " + n)


if __name__ == "__main__":
    main()
