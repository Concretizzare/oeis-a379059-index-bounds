# Surjectivity of OEIS A377091 and explicit index bounds for A379059

Preprint and reproducibility companion for the Left to Solve problem on the greedy square-difference sequence. [Problem statement](https://lefttosolve.com/p/oeis-a379059)

**Author** Davide Colleluori, Independent researcher. [ORCID](https://orcid.org/0009-0009-5145-5279)

**Preprint v1.0** December 2, 2026. [PDF and LaTeX source](https://github.com/Concretizzare/oeis-a379059-index-bounds/releases/tag/v1.0) · [Zenodo, DOI 10.5281/zenodo.24735220](https://doi.org/10.5281/zenodo.24735220)

We prove that every integer occurs in A377091. If `k(n)` is the zero-based index of the positive integer `n`, then `|k(n) − 2n| < 2√n` for `n ≥ 10` and `|k(n) − 2n| < 1.59√n` for `n ≥ 1000`. The proof combines induction across successive half-squares with exact finite certificates. The normalized error has global maxima `8/√19` and `60/√1569` on the respective ranges, and limit superior `√2`.

Surjectivity alone was proposed earlier in a computer-assisted manuscript by Akshaj Satyawada (July 2026), and a proof by N. J. A. Sloane and Paolo Xausa was announced in OEIS A377091 (October 2026). The nonnegative and nonpositive halves of surjectivity were also proved in Lean on Left to Solve by xor2k (statements oeis-a379873 and oeis-a379874, merged December 2, 2026, 01:11 UTC). The Sloane–Xausa announcement also covers Conjecture 4 of A377091, which follows from the A379067 statement proved in [lean/oeis-a379067.lean](lean/oeis-a379067.lean). Our proof is independent; the explicit index bounds are, to our knowledge, new. See the preprint, section on prior work.

## Reproduce the checks

From the repository root, run these commands in Bash with Clang and Python 3. Keep Python assertions enabled. Each `run90` command has a 90-second limit.

```bash
set -e -o pipefail
cd certificates
run90() {
  python3 -c 'import subprocess, sys; subprocess.run(sys.argv[1:], timeout=90, check=True)' "$@"
}
run90 clang -std=gnu17 -O3 -Wall -Wextra -Werror esplora.c -lm -o esplora
run90 clang -std=gnu17 -O3 -Wall -Wextra -Werror verifica_base.c -o verifica_base
run90 python3 -B -u induzione.py
run90 ./esplora 501000 0 1000001 | { run90 ./verifica_base && cat >/dev/null; }
run90 ./esplora 100000000 > esplora-100m.txt
```

On the preprint preparation machine, the finite-state certificate took about 8.7 s, the independent base scan 3.6 s, and the exploration through 100 million positives 19.5 s. The last run reports the two finite records in the block headed `limite 1000000`. Detailed expected outputs, supporting checks and their timings are in the [certificate guide](certificates/README.md).

## Lean

[`lean/oeis-a379059.lean`](lean/oeis-a379059.lean) proves the Left to Solve statement `OMA.S_oeis_a379059.main` in Lean 4, with the versions pinned by Left to Solve (Lean v4.33.1, Mathlib `0df444a3`, formal-conjectures `9097e2f`). The official checker `tools/check.sh`, run locally, accepted it with axioms `propext`, `Classical.choice` and `Quot.sound` only. Verification steps are in [lean/README.md](lean/README.md). The same proof also gives the Left to Solve statements `oeis-a382715` (surjectivity) and `oeis-a379786` (the two bounds), in [lean/oeis-a382715.lean](lean/oeis-a382715.lean) and [lean/oeis-a379786.lean](lean/oeis-a379786.lean). It also gives `oeis-a379067` (the smallest missing positive number, A379067) and the step `oeis-a383442.R1.H2` (the square transform of A383442), in [lean/oeis-a379067.lean](lean/oeis-a379067.lean) and [lean/oeis-a383442.R1.H2.lean](lean/oeis-a383442.R1.H2.lean); see [lean/README.md](lean/README.md).

## AI assistance

Davide Colleluori directed the work and is responsible for the preprint. OpenAI Codex assisted with the mathematical work, literature searches, exact computation, Lean formalization, and writing. Claude Opus 5.5 and a separate Codex session each conducted a read-only mathematical review and reran the certificates independently.

## Licensing and citation

The manuscript and its LaTeX source are [CC BY 4.0](LICENSE-PAPER). The Lean, C and Python sources are [Apache 2.0](LICENSE). See [NOTICE](NOTICE) and [CITATION.cff](CITATION.cff) for attribution and citation metadata.
