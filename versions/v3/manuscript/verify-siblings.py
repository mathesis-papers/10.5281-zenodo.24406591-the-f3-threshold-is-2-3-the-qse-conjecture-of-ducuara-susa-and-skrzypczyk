import json

import sympy as algebra


probability, radius, upper, lower, coherence = algebra.symbols(
    'probability radius upper lower coherence', real=True
)
pauli = (
    algebra.Matrix([[0, 1], [1, 0]]),
    algebra.Matrix([[0, -algebra.I], [algebra.I, 0]]),
    algebra.diag(1, -1),
)
bell = algebra.Matrix([1, 0, 0, 1]) / algebra.sqrt(2)
density = probability * bell * bell.H + (1 - probability) * algebra.eye(4) / 4
effect_root = algebra.kronecker_product(
    algebra.diag(algebra.sqrt(1 + radius), algebra.sqrt(1 - radius)), algebra.eye(2)
)
filtered = effect_root * density * effect_root
correlation = algebra.Matrix(3, 3, lambda row, column: algebra.trace(
    filtered * algebra.kronecker_product(pauli[row], pauli[column])
))
expected = algebra.diag(
    probability ** 2 * (1 - radius ** 2),
    probability ** 2 * (1 - radius ** 2),
    probability ** 2,
)
assert algebra.simplify(algebra.trace(filtered) - 1) == 0
assert (correlation * correlation.T - expected).applyfunc(algebra.simplify) == algebra.zeros(3)
assert algebra.cancel(
    (coherence ** 2 + (upper - lower) ** 2) / (upper + lower) ** 2 - 1
    - (coherence ** 2 - 4 * upper * lower) / (upper + lower) ** 2
) == 0
print(json.dumps({
    'status': 'pass',
    'symbolic_identities': [
        'normalized isotropic state after diagonal one-sided filtering',
        'filtered isotropic correlation Gram matrix',
        'symmetric-family CHSH lower-bound identity',
    ],
    'scope': 'exact algebra supporting the written CHSH sibling proofs in note.tex',
}, indent=2, sort_keys=True))
