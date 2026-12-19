# Loopless counterexamples to the Wang–Qin–Xia stability conjecture via the Wang–Gao construction

Build `note.tex` with `tectonic note.tex` (Tectonic 0.17.0), or run `pdflatex note.tex` twice with a TeX distribution providing Latin Modern, AMS packages, `geometry`, `booktabs`, `hyperref`, and `xurl`. The bibliography is included in `note.tex`.

Run `python3 verify.py` to reproduce `checks.txt` using only the Python standard library. It checks every ordered pair of labelled symmetric two-vertex factors of the path, allowing loops. For each of `m = 3, 4, 5` it checks neighborhood inclusion, the independence number, diagonality of compatible permutations of the two layers of the double cover, and preservation of adjacency by the mixer. Twin-freeness makes the right permutation unique for each left candidate; the verified neighborhood order restricts left candidates to block permutations and swaps of the two middle types within blocks.

The note proves the family for all `m >= 3`. The linked Lean declaration `result` refutes Conjecture 1.3 using `m = 3`. The declaration `loopless_family_stable_nontrivially_unstable` proves the family for all `m >= 3`, and `tf_diagonal` proves the two-fold diagonality used in the corollary. The attaining independent set, path factorization, corollary and literature comparisons are written arguments. The finite checks cover the domains listed above.

License: Creative Commons Attribution 4.0 International (CC BY 4.0).
