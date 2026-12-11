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
| `report/` | Submodule: the Overleaf project with the reports and slides |
| `sync.sh` | Pulls the code and the report and pins the report. Run it every session |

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
   Claude Code can push from then on.
4. **Python environment:**

   ```sh
   python -m venv .venv && source .venv/Scripts/activate    # Windows Git Bash
   pip install -r requirements.txt
   ```

5. **Papers:** put the project statement and the papers into `references/papers/` under the
   names in `references/README.md`.

## Adding the report (Overleaf)

Create a blank project on Overleaf, copy its git URL (Menu → Integrations → Git), then:

```sh
git submodule add https://git@git.overleaf.com/<id> report
git commit -m "report: Overleaf project as a submodule" && git push
```

The first time, git asks for the Overleaf password: paste an Overleaf git token (Account
Settings → Git integration → *Generate token*). **Overleaf's git limits:** one branch; no
force-push; no submodules, symlinks or LFS inside the project.

## Working

```sh
./sync.sh                         # every session: pull the code and the report, pin the report
pytest                            # must pass before every commit
python -m experiments.<name>      # regenerate a figure or table into results/
git add -A && git commit -m "R2: ..." && git push
cd report && git add -A && git commit -m "Progress report: ..." && git push   # lands on Overleaf
cd .. && git add report && git commit -m "report: ..." && git push           # pin it here
```

## Reproducing the results

Every random draw (noise, starting points, virtual patients) takes its seed from
`src/config.py`. With the packages in `requirements.txt`, running each script in `experiments/`
regenerates every figure and table in `results/` exactly.
