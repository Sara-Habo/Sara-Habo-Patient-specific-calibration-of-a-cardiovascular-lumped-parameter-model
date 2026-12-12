# Patient-specific calibration of a cardiovascular lumped-parameter model

Course project for **SBE 630 Optimization in Biomedical Engineering I** (Fall 2026), Topic 3:
calibrating a 0D circulation model to (synthetic) patient data by nonlinear least squares, solved
with the gradient-based methods of Martins and Ning, *Engineering Design Optimization*, Chapters
4 and 5. It follows Tonini et al., *Int J Numer Methods Eng* 2025 (doi:10.1002/nme.7648), at the
student scale the project statement sets: a three-element Windkessel first, then a two-chamber or
closed-loop circulation. **AI agents: read [`CLAUDE.md`](CLAUDE.md) first.**

| Path | What it holds |
|---|---|
| `src/` | Model, loss, gradients and the optimizers written here |
| `tests/` | `pytest` suite: gradient checks, parameter recovery on clean data |
| `experiments/` | One script per figure or table of the report |
| `results/` | The figures and tables those scripts write |
| `docs/Topic3_Project_Plan.docx` | The plan: every requirement, in order |
| `references/` | The list of papers; the PDFs go in `references/papers/` and are **git-ignored** |
| `report/` | LaTeX sources of the progress report, final report and slides |
| `sync.sh` | Pulls the latest version from GitHub. Run it every session |

## One-time setup

1. **GitHub repository.** On github.com: *New repository*, name it, set it **Private**, and leave
   it empty (no README, no .gitignore, no licence).
2. **GitHub token.** Settings → Developer settings → Personal access tokens → *Fine-grained
   tokens* → *Generate new token*. Repository access: *Only select repositories* → this one.
   Permissions: *Contents: Read and write*. Copy it; it is shown once.
3. **Connect and push**, in Git Bash in this folder:

   ```sh
   git config --global credential.helper store
   git remote add origin https://github.com/<user>/<repo>.git
   git push -u origin main
   ```

   Git asks for your GitHub username and a password: paste the token (nothing appears while you
   paste). Git keeps it in `~/.git-credentials`, readable only by you, and never asks again, so
   Claude Code can push from then on (after you approve each diff).
4. **Python environment:**

   ```sh
   python -m venv .venv && source .venv/Scripts/activate    # Windows Git Bash
   pip install -r requirements.txt
   ```

5. **Papers:** put the project statement and the papers into `references/papers/` under the
   names in `references/README.md`.

## The report and Overleaf

The report lives in `report/` and is versioned with the code; this copy is the master copy.
Figures come straight from `results/` (`\graphicspath{{../../results/}}`).

To compile or edit on Overleaf, run `python report/make_overleaf_zip.py`. It writes
`report/build/overleaf.zip` with the three reports, a copy of `refs.bib` next to each `main.tex`
(Overleaf ignores the local `latexmkrc` that points BibTeX at the shared file) and the figures in
`results/`. On Overleaf: *New Project → Upload Project*, then *Menu → Main document* →
`report/<name>/main.tex`. If you edit there, download the project (*Menu → Download → Source*) and
copy the changed `.tex` files back into `report/` before the next commit, so the two copies do not
drift apart; reference edits go into the master `report/refs.bib`.

## Working

```sh
./sync.sh                         # every session: pull the latest version
pytest                            # must pass before every commit
python -m experiments.<name>      # regenerate a figure or table into results/
git add -A && git commit -m "R2: ..." && git push
```

## Reproducing the results

Every random draw (noise, starting points, virtual patients) takes its seed from
`src/config.py`. With the packages in `requirements.txt`, running each script in `experiments/`
regenerates every figure and table in `results/` exactly.
