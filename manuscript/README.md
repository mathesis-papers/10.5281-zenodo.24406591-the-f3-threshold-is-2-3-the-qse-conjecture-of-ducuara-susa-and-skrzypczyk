# The F3 threshold is 2/3

Haobo Ma (ChronoAI Pte Ltd, Singapore), then Wenlin Zhang (National University of Singapore; ChronoAI Pte Ltd, Singapore).

License: Creative Commons Attribution 4.0 International, CC BY 4.0.

## Results and sources

The posing source is Ducuara, Susa and Skrzypczyk, *Physical Review A* **110**, 022435 (2024), arXiv:2406.03945v1, Section II, p. 3, QSE conjecture and following paragraph; the filtering criterion is Section III.C, Result 2, p. 6.

For every two-qubit state, the note proves `F3 <= max(sqrt(3(1-c_B)),1)` and constructs violating states at exactly the centre lengths `0 <= c_B < 2/3`. The literal decimal exclusion cutoff `0.66` is corrected to `2/3`, including equality.

The same estimates establish the sharp CHSH and fully entangled fraction bounds in Milne et al., arXiv:1404.3951v2, Section V, Conjectures 1–2. Their 2014 canonical-state results are antecedents to these general-state bounds. For the singlet-plus-product family, the full one-sided F3 optimum is `1` for `p <= 1/2` and `sqrt(1+2(2p-1)^2/(-3p^2+6p-2))` for `p > 1/2`. One-sided CHSH violation occurs exactly for `p > 2/3`.

The mixture and its unfiltered F3 condition already appear in Mukherjee, Patro and Ganguly, arXiv:2106.12759v1 (2021), Section IV.D, Eqs. (33)–(34), later published in *Quanta* **12**, 1–21 (2023). Their v2 gives related diagonal-filter formulas; the full arbitrary-filter optimum here extends that setting. Trinh, arXiv:2608.17609v1 (2026), Section II, Eq. (16), independently lists the unfiltered F3 and CHSH transitions for a locally equivalent family. Pramanik et al., *Physical Review A* **99**, 030101(R) (2019), Section II, Eqs. (1) and (5), give the asymmetric noisy family and its isotropic-state filter; the note establishes its full Alice-only F3 optimum and a certified Bob-inaccessible region. A further corollary gives explicit symmetric-family regions with AB-inaccessible hidden F3 violation.

Bob's orthonormal frame is optimized. A fixed laboratory frame may give a smaller value; the universal bound still applies, and rotating the witnesses gives the same threshold. Absence of F3 violation is distinct from a local-hidden-state model for all measurements.

## Related work and CHSH consequences

The canonical spectral estimate follows from Bravyi, arXiv:quant-ph/0301014v2 (2003), Eq. (2), p. 3. The canonical purity estimate is the specialization `a=0` of Morelli, Eltschka, Huber and Siewert, arXiv:2303.11400v1 (20 March 2023), Theorem 1, Eq. (1), pp. 1–2; it was published in *Physical Review A* **109**, 012423 (2024), where it is Theorem 1, Eq. (4). The note credits both antecedents and their shared leading-eigenvector/remainder proof method, and supplies the complete specialization and proof.

Ducuara, Susa and Reina, arXiv:2005.06339v1 (2020), Table I, give general X-state correlation formulas; their v2 (2022), Section V.D, p. 11, gives the singlet-plus-product family and its asymptotic two-sided filtering construction. These are additional antecedents, not an arbitrary one-sided optimization.

Xing and Yang, *Bounding entanglement and Bell nonlocality for arbitrary two-qubit state via quantum steering ellipsoid* (2026), DOI `10.1088/1402-4896/ae5354`, is related QSE-volume work. Its full text is unavailable for comparison. The unresolved overlap is whether its results imply the centre-only CHSH or fully entangled fraction bounds, or a reusable filtering inequality yielding the F3 bound or one-sided optima. No novelty relative to that work is asserted; all mathematical statements here have self-contained proofs.

The asymmetric family also has full Alice-only CHSH optimum `sqrt(2)p`, giving an Alice-accessible, Bob-inaccessible region when `p > 1/sqrt(2)` and `c_A >= 1/2`. In the symmetric family, the sufficient conditions `z(1-p) >= 1/2` and `C^2 > 4HJ` certify AB-inaccessible hidden CHSH violation; the note defines these parameters and proves that such regions exist for every `0 < p < 1/2`.

With the source's normalization `B=beta/2`, the maximal quantum CHSH value is `sqrt(2)`; the entries `HB=2` in its Table I, cases 2 and 5, are corrected accordingly.

Wollmann et al., *Maximisation of Quantum Correlations under Local Filtering Operations* (2019), DOI `10.1109/CLEOE-EQEC.2019.8871647`, is also credited. Its full proceedings text is unavailable; whether it contains an analytic one-sided F3 optimization covering the mixture remains unresolved. No priority relative to this contribution is asserted.

## Build

The self-contained `note.tex` has an embedded bibliography and no figures. With Tectonic **0.17.0**:

```sh
tectonic --untrusted note.tex
```

Alternatively:

```sh
pdflatex -interaction=nonstopmode -halt-on-error note.tex
pdflatex -interaction=nonstopmode -halt-on-error note.tex
```

BibTeX and shell escape are unnecessary.

## Exact algebra and finite checks

With Python 3.10 or newer:

```sh
python3 -m pip install -r requirements.txt
python3 verify.py > verification.json
python3 verify-siblings.py > sibling-verification.json
```

The deterministic output lists 38 symbolic identities, 2,925 rational threshold parameters, 12,834 quasi-distillable filter pairs, 6,394 one-sided optimality comparisons, 70 exact density-matrix examples and 24 general complex-filter checks. Its explicit examples include the decimal-cutoff counterexample and a symmetric-family hidden-violation certificate. These finite checks supplement the written all-state and all-parameter proofs.

## Lean declaration scope

All three declarations use complex positive semidefinite trace-one two-qubit matrices. The PDF contains direct links to the following exact files:

- `SteeringEllipsoidFThreeThreshold.result`: the universal F3 bound and violating witnesses at every real `0 <= t < 2/3`, using Bob's centre and an optimized orthonormal Bob frame.
- `SteeringEllipsoidCHSH.result`: the CHSH bound with a sharp supremum at each Alice-centre length, in normalization `beta=2B`.
- `SteeringEllipsoidFullyEntangledFraction.result`: the fully entangled fraction bound with an attaining state at each Alice-centre length.

Exchanging parties yields the Bob-centre CHSH and fully entangled fraction versions. The frame/Frobenius equality, general filter identity and filtering/example-family corollaries have written proofs in the note; they are not clauses of those three declarations. The exact optimal F3 envelope and arbitrary-state one-sided optima remain separate questions.

## Files

- `note.tex`: all statements, complete proofs, coverage mapping and thirteen references.
- `metadata.json`: bibliographic identity, author order, license and a pinned evidence link.
- `verify.py`, `requirements.txt`: exact symbolic and finite checks.
- `verification.json`: deterministic output of the command above.
- `verify-siblings.py`, `sibling-verification.json`: three exact algebraic identities for the additional CHSH corollaries.

The readable PDF is supplied separately as `note.pdf`.
