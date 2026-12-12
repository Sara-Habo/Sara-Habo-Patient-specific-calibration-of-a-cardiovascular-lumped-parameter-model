# CLAUDE.md — SBE 630 course project, Topic 3

This repository holds Sara Habo's course project for **SBE 630 Optimization in Biomedical
Engineering I** (Prof. Muhammad Rushdi, Fall 2026, 60% of the grade): **patient-specific
calibration of a cardiovascular lumped-parameter (0D) model**, Topic 3 of the project statement.
It is a solo project. **Read this file before doing anything, and follow it.** Any agent (Claude
Code, Codex, Cursor) follows the same rules.

## How the repository is built

```
GitHub: Sara-Habo/Sara-Habo-Patient-specific-calibration-of-a-cardiovascular-lumped-parameter-model
├── CLAUDE.md  README.md  sync.sh  requirements.txt
├── src/              model, losses, gradients, own optimizers (importable package)
├── tests/            pytest: gradient checks, recovery of the true parameters on clean data
├── experiments/      one script per figure or table of the report; writes to results/
├── results/          figures (PDF/PNG) and tables (CSV) the report uses
├── docs/             Topic3_Project_Plan.docx: the step-by-step plan (steps 1-37)
├── references/       README.md lists the papers; papers/ holds the PDFs, never committed
└── report/           LaTeX, IEEE conference format: proposal/, progress/, final/, refs.bib (plain folder)
```

`report/` is a plain folder in this repository; **the copy here is the master copy** of the
report. Overleaf has no git link (the account has no Overleaf git access): to edit or compile there,
the user uploads a zip of `report/` (README, *The report and Overleaf*). Figures are read straight
from `results/` (`\graphicspath{{../../results/}}`), so the zip carries a copy of them. If the user
edits on Overleaf, they download the project and drop the changed `.tex` files back into `report/`;
show them the diff before committing, and never overwrite their Overleaf edits silently.

Both reports use **IEEE conference format** (`\documentclass[conference]{IEEEtran}`, IEEEtran
bibliography style, one shared `report/refs.bib`). Build inside `report/proposal/`,
`report/progress/` or `report/final/` with plain `latexmk` (each folder's `latexmkrc` writes to
`build/` and points BibTeX at `report/refs.bib`); it must end with no errors or undefined
references. For an Overleaf upload, put a copy of `refs.bib` next to `main.tex`. Lengths: proposal 1-2 pages, progress report 2-3 pages, final report 8-12 pages (statement,
Section 6); count them in the IEEE two-column layout and cut words, not margins or font size.
Sections, in this order, for both reports: Abstract, Introduction, Materials and Methods, Results
and Discussion, Conclusion, References. Author line: Sara Mohamed Habo, Systems and Biomedical
Engineering Department, Cairo University, sara.habo@eng.cu.edu.eg.

## Every session: sync

Run `./sync.sh` at the start of every session. It pulls this repository from GitHub (stashing any
unfinished edits around the pull). If it stops on a conflict, show the user git's message and
resolve it with them.

## What the project must deliver

The source of truth is `references/papers/project-statement.pdf` (Sections 2, 4 Topic 3, 6, 7);
the order of work is `docs/Topic3_Project_Plan.docx`. Every piece of work serves one of these:

| Element | What it needs |
|---|---|
| R1 Formulation | Standard form; classification; justified modeling choices; scaling of variables, objective, constraints |
| R2 Derivatives | Gradient by at least two independent means (AD or sensitivities vs finite differences or complex step); report the check errors |
| R3 Algorithms | At least one method implemented here (BFGS + strong-Wolfe line search) and a mature solver (SciPy); steepest descent or nonlinear CG, quasi-Newton, line search vs trust region |
| R4 Optimality | Gradient norm or KKT residuals; active set; Lagrange multipliers **with units**, interpreted; reduced-Hessian eigenvalues |
| R5 Robustness | Several starting points; scaling and tolerance studies; histories vs iterations **and** function evaluations |
| R6 Interpretation | Physiological plausibility; at least one sensitivity of the optimum to a model parameter; at least one limitation |
| R7 Reproducibility | This repository, README, fixed seeds, `requirements.txt`, tests |
| Topic 3 | Synthetic patient; SD vs BFGS vs L-BFGS-B vs trust region; Hessian / JᵀJ eigenvalues and flat directions; effect of log-scaling; more noise and fewer measurements |

Model: the statement's student-scale model, **not** the full model of Tonini et al. Stage A is a
three-element Windkessel driven by an aortic flow waveform with synthetic noisy pressure; Stage B
is a two-chamber or closed-loop circulation. From Tonini et al. we take the loss (Eq. 20), the
rRMSE < 0.1 success test (Eq. 25), the noise levels (Table 3), the periodicity check (Eq. 23), and
the test design (20 patients, 20 starts, 20 noise draws).

Deadlines: progress report and presentation 1, **16/12/2026**; presentation 2, **21/01/2027**;
final presentation, **28/01/2027**; final report (8-12 pages) and repository link, **30/01/2027**.

## Code conventions

- **Python 3.13**, NumPy, SciPy, JAX, Matplotlib, pytest; versions in `requirements.txt`. Add a
  package there in the same commit that first imports it.
- **Units:** mmHg, mL, s throughout (so R in mmHg·s/mL, C in mL/mmHg). Say the unit in every
  docstring, axis label and table header.
- **Design variables are log-parameters** (x = log θ). Residuals are divided by the noise σ, so
  the objective is dimensionless and of order 1.
- **ODE integration** uses our own fixed-step integrator (RK4 or implicit trapezoid), written so
  that JAX, complex-step and forward sensitivities all differentiate the same code. Do not use
  `solve_ivp` inside the objective.
- **Randomness:** every script takes its seed from one place (`src/config.py`, `SEED`); never call
  an unseeded generator.
- **Every figure and table** in the report comes from one script in `experiments/`, run as
  `python -m experiments.<name>`, writing to `results/`. Never edit a result by hand.
- **Tests:** `pytest` must pass before a commit. A gradient test never gets its tolerance loosened
  to make it pass: find out which side is wrong.

## Grounded answers

- Facts about the method, model or numbers in the papers come from the PDFs in
  `references/papers/`: find the page with `pdftotext -f N -l N <file> -`, read it, and cite
  paper, equation, table or page. If a paper is missing, ask for it rather than answer from memory.
- Requirements come from the statement, quoted with its section number; do not invent a
  requirement or a deadline.

## Committing

1. Run `pytest` (and the experiment scripts that changed).
2. **Show the user the diff and wait for their OK.** Never commit or push without it.
3. Commit with a message that says what changed and which plan step it serves
   (`R2: complex-step gradient check (step 10)`), then `git push`.
4. The report is committed like code (`report: progress report, results section`). LaTeX build
   output stays out of git.

Never force-push, rewrite published history, or delete files you did not create. Pull before you
push.

## Never

- **Print, copy or commit a token** (`~/.git-credentials`), or ask the user to paste one into the
  chat. Logins happen in the user's own terminal.
- **Commit the papers or the statement** (`references/papers/` is git-ignored): they are
  copyrighted or course material.
- **Commit large or generated files**: virtual environments, caches, LaTeX build output.
- **Edit this file, `sync.sh` or `.gitignore`** without saying so and getting the user's OK.
