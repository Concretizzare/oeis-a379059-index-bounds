# Lean

`oeis-a379059.lean` proves the Left to Solve statement `OMA.S_oeis_a379059.main` as `theorem OMA.solution : type_of% @OMA.S_oeis_a379059.main`, the form required by the Left to Solve checker. The file imports the official statement module `OMAStatements.S_oeis_a379059` and Mathlib only, and uses neither `sorry` nor `native_decide`.

Pinned versions, as fixed by the Left to Solve catalogue: [formal-conjectures](https://github.com/google-deepmind/formal-conjectures) at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53`, Lean `v4.33.1` and Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`.

## Verify

Follow section 1 of the Left to Solve [VERIFY.md](https://github.com/lefttosolve2/open-math-agents/blob/main/VERIFY.md): clone `open-math-agents`, check out formal-conjectures at the pinned commit with the Mathlib cache, copy this file to `proofs/oeis-a379059.lean` and run

```sh
tools/check.sh proofs/oeis-a379059.lean verdict.json && cat verdict.json
```

A local run of the official checker on December 2, 2026 returned `accepted`, with reason `kernel accepted; axioms within propext, Classical.choice, Quot.sound`, in 680 s including the build of the statement module. The verdict, without the compiler warnings, is in [`verdict-local.json`](verdict-local.json).

The proof follows the preprint: an executable model of the sequence linked to the official definition, the base segment up to index 1,000,001 certified by kernel computation in compressed periodic windows, the half-square induction step with the finite certificates of Sections 3–4 checked by `decide +kernel`, and the final estimates.

SHA-256 of `oeis-a379059.lean`: `2fb9edac9a1c59c364a4da733ad209de894eca59ddd8bb9f19dcf93f75860fd4`.

## Derived Left to Solve statements (December 5, 2026)

Two further catalogue statements follow from the same proof. Each file is a separate Left to Solve proof, adapted from `oeis-a379059.lean`, with the same pinned versions.

| File | Statement | Content | Local verdict |
|---|---|---|---|
| [`oeis-a382715.lean`](oeis-a382715.lean) | `OMA.S_oeis_a382715.main` | Every integer appears in A377091 (same definitions as A379059) | [accepted](verdict-local-oeis-a382715.json), 455 s |
| [`oeis-a379786.lean`](oeis-a379786.lean) | `OMA.S_oeis_a379786.main` | The two explicit bounds for A379786; the lemma `walk_eq_sequence` identifies every `IsSquareDifferenceWalk` with the recursive sequence | [accepted](verdict-local-oeis-a379786.json), 568 s |

Both verdicts: `kernel accepted; axioms within propext, Classical.choice, Quot.sound`. Verify each file as above, copying it to `proofs/<id>.lean`.

SHA-256 of `oeis-a382715.lean`: `bc0a631a670df40a81089804545c2f36382837f3a0c4793c9f1edbbd0e4805ff`.
SHA-256 of `oeis-a379786.lean`: `7d652c1dcd355aac9f2808659feb62a94c94829c8e41bf9cb060756367439076`.

## More derived statements (December 5, 2026)

| File | Statement | Content | Local verdict |
|---|---|---|---|
| [`oeis-a379067.lean`](oeis-a379067.lean) | `OMA.S_oeis_a379067.main` | For the smallest missing positive number f(n) after A377091(n) (A379067), lim sup \|f(n) − n/2\|/√n = 1/2. The eventual upper bound comes from the sharp index bound, the frequent lower bound from the first crossing of each new square | [accepted](verdict-local-oeis-a379067.json), file 424 s |
| [`oeis-a383442.R1.H2.lean`](oeis-a383442.R1.H2.lean) | `OMA.R_oeis_a383442_R1.H2` | Step of the merged reduction `oeis-a383442.R1`: surjectivity of the square transform, which is the walk of A377091; a short bridge identifies the two definitions | [accepted](verdict-local-oeis-a383442.R1.H2.json), file 847 s |

Both verdicts: `kernel accepted; axioms within propext, Classical.choice, Quot.sound`. The step file needs the reduction `reductions/oeis-a383442.R1.lean` of the Left to Solve repository; copy it to `proofs/oeis-a383442.R1.H2.lean` to verify.

SHA-256 of `oeis-a379067.lean`: `188ca4edae5a36fd58e73b039624c5a9091aa2064437b946b7caffad6dad34a0`.
SHA-256 of `oeis-a383442.R1.H2.lean`: `8c0c9458fe8ea6060ecb0015dc0598bc4a49a8a7b941e122df50458ec574d85d`.
