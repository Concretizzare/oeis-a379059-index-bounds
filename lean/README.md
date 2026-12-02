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
