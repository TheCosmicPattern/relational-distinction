# Primary sources — archival historical comparator register (not redistributed)

> **Archival note:** Since `v7.3.45`, no theorem or proof in this repository imports the external November 2026 developments below; they are listed strictly as historical comparators (see [`PROVENANCE_AND_STANDING.md`](../PROVENANCE_AND_STANDING.md) and [`REFERENCES.md`](../REFERENCES.md)).

This directory records the public homes of external third-party documents referenced in earlier working drafts (`pre-v7.3.45`); it does **not** redistribute them. The third-party documents below are other authors' work and are deliberately kept out of version control (see the repository `.gitignore`).

Nothing this repository *runs* depends on these files: no script opens them (the data files the review scripts read are their own, in `scripts/`).

| filename | what it is | historical archival role | how to obtain it |
| :--- | :--- | :--- | :--- |
| `zeta_paper.pdf`, `zeta_paper.txt` | *The Alpöge–Claude proof of the Riemann hypothesis explained for the Riemann zeta function*, working draft of **21 November 2026 (v1, 164 pp.)**, written by Claude Fable 5.2, Codex Astra 6.2 and Gemini Carbon at the behest of Michael O. Rubinstein — a human-readable guide to Alpöge's Lean-verified proof. Its abstract notes that the proof of its main inequality is taken from the Lean development and is not proved in the draft itself | historical comparator from pre-`v7.3.45` drafts (archived in `PROVENANCE_AND_STANDING.md`); never imported as a proof step | public: `https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/` (the page also carries v2, 22 Nov 2026, 265 pp.) |
| `alpo_remark.pdf` | L. Alpöge's four-page announcement of the Lean development | historical comparator (not imported) | public: `https://alpo.ge/remark.pdf` |
| *(external Lean archive, not stored here)* | the 2026 Alpöge–Claude machine-checked Lean proof of RH / Dirichlet GRH — both the original full archive **and the 25 Nov 2026 condensed development** | historical verification context (not imported) | `alpo.ge/lean.tar.gz.part01..14` (original). Independent verification pages: `https://math.mit.edu/~drew/grh/` (original) and `https://math.mit.edu/~drew/shortgrh/` (the condensed development of 25 Nov 2026, source `github.com/lsernau/grh-lean`); joint statement of the Lean FRO and the Mathlib Initiative, 21 Nov 2026, `https://leanprover-community.github.io/blog/posts/riemann-hypothesis/` |

Every classical and comparative work cited by the manuscript is listed with its public identifier in the repository-root [`REFERENCES.md`](../REFERENCES.md).
