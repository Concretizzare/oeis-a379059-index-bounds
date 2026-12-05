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
