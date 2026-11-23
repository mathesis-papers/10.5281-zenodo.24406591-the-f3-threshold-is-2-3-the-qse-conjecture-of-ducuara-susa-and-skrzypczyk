import itertools
import json
import random
from fractions import Fraction

import sympy as algebra


symbolic_checks = []
pauli = (
    algebra.Matrix([[0, 1], [1, 0]]),
    algebra.Matrix([[0, -algebra.I], [algebra.I, 0]]),
    algebra.diag(1, -1),
)
identity = algebra.eye(2)


def assert_zero(expression, name):
    if isinstance(expression, algebra.MatrixBase):
        residuals = list(expression)
    else:
        residuals = [expression]
    assert all(algebra.cancel(algebra.expand(value)) == 0 for value in residuals), name
    symbolic_checks.append(name)


def tensor(left, right):
    return algebra.kronecker_product(left, right)


def trace_product(left, right):
    return algebra.expand(algebra.trace(left * right))


def readouts(density):
    alice = algebra.Matrix([trace_product(density, tensor(operator, identity)) for operator in pauli])
    bob = algebra.Matrix([trace_product(density, tensor(identity, operator)) for operator in pauli])
    correlation = algebra.Matrix(3, 3, lambda row, column: trace_product(density, tensor(pauli[row], pauli[column])))
    return alice, bob, correlation


def partial_bob(matrix):
    return algebra.Matrix(2, 2, lambda row, column: sum(matrix[2 * alice + row, 2 * alice + column] for alice in range(2)))


def purity_difference(matrix):
    marginal = partial_bob(matrix)
    return algebra.expand(algebra.trace(matrix * matrix) - algebra.trace(marginal * marginal))


def correlation_energy(matrix):
    return algebra.expand(sum(value ** 2 for value in matrix))


alice_symbols = algebra.Matrix(algebra.symbols('alice_0:3', real=True))
bob_symbols = algebra.Matrix(algebra.symbols('bob_0:3', real=True))
correlation_symbols = algebra.Matrix(3, 3, algebra.symbols('correlation_0:9', real=True))
generic_density = algebra.eye(4)
for index in range(3):
    generic_density += alice_symbols[index] * tensor(pauli[index], identity)
    generic_density += bob_symbols[index] * tensor(identity, pauli[index])
    for column in range(3):
        generic_density += correlation_symbols[index, column] * tensor(pauli[index], pauli[column])
generic_density /= 4
generic_energy = correlation_energy(correlation_symbols)
generic_delta = purity_difference(generic_density)
assert_zero(4 * generic_delta - generic_energy + 1 - alice_symbols.dot(alice_symbols) + bob_symbols.dot(bob_symbols), 'Bloch purity difference')
directions = [algebra.eye(3)[:, index] for index in range(3)]
directions.append(algebra.Matrix([algebra.Rational(2, 3), algebra.Rational(1, 3), algebra.Rational(2, 3)]))
for index, direction in enumerate(directions):
    spin = sum((direction[axis] * pauli[axis] for axis in range(3)), algebra.zeros(2))
    transform = tensor(spin * pauli[1], pauli[1])
    flipped_density = transform * generic_density.T * transform.H
    image = correlation_symbols.T * direction
    residual = generic_energy - image.dot(image) + alice_symbols.dot(direction) ** 2
    residual += 2 * trace_product(generic_density, flipped_density) - 1 - 2 * generic_delta
    assert_zero(residual, f'Spin-flip identity direction {index + 1}')

left_block = algebra.Matrix(2, 2, algebra.symbols('left_0:4'))
right_block = algebra.Matrix(2, 2, algebra.symbols('right_0:4'))
assert_zero(algebra.trace(left_block * right_block) - algebra.trace(left_block) * algebra.trace(right_block) - left_block.det() - right_block.det() + (left_block + right_block).det(), 'Two-qubit determinant polarization')
filter_first, filter_second = algebra.symbols('filter_first filter_second', real=True)
filter_matrix = tensor(algebra.diag(filter_first, filter_second), identity)
filtered_generic = filter_matrix * generic_density * filter_matrix.H
assert_zero(purity_difference(filtered_generic) - filter_first ** 2 * filter_second ** 2 * generic_delta, 'Diagonal-filter purity scaling')

parameter_t, parameter_s, amplitude_p = algebra.symbols('parameter_t parameter_s amplitude_p', real=True)
witness = algebra.Matrix([
    [1 + parameter_s, 0, 0, amplitude_p],
    [0, 0, 0, 0],
    [0, 0, parameter_t * (1 - parameter_s), 0],
    [amplitude_p, 0, 0, (1 - parameter_t) * (1 - parameter_s)],
]) / 2
witness_alice, witness_bob, witness_correlation = readouts(witness)
assert_zero(algebra.trace(witness) - 1, 'Witness normalization')
assert_zero(witness_alice - algebra.Matrix([0, 0, parameter_s]), 'Witness Alice marginal')
assert_zero(witness_bob - algebra.Matrix([0, 0, parameter_t + (1 - parameter_t) * parameter_s]), 'Witness Bob marginal')
expected_correlation = algebra.diag(amplitude_p, -amplitude_p, 1 - parameter_t + parameter_t * parameter_s)
assert_zero(witness_correlation - expected_correlation, 'Witness correlation matrix')
assert_zero(witness_bob - witness_correlation.T * witness_alice - algebra.Matrix([0, 0, parameter_t * (1 - parameter_s ** 2)]), 'Witness centre numerator')
assert_zero(((1 + parameter_s) * (1 - parameter_t) * (1 - parameter_s) - amplitude_p ** 2).subs(amplitude_p ** 2, (1 - parameter_t) * (1 - parameter_s ** 2)), 'Witness positive rank-one block')
denominator = 2 - 2 * parameter_t - parameter_t ** 2
selected_s = parameter_t * (1 - parameter_t) / denominator
witness_energy = 2 * (1 - parameter_t) * (1 - parameter_s ** 2) + (1 - parameter_t + parameter_t * parameter_s) ** 2
assert_zero(((witness_energy - 1) * denominator).subs(parameter_s, selected_s) - (2 - 3 * parameter_t) ** 2, 'Threshold-energy identity')

frame_constant = algebra.sqrt(3) / 3
balanced_frame = algebra.Matrix([
    [(1 + frame_constant) / 2, (frame_constant - 1) / 2, frame_constant],
    [(frame_constant - 1) / 2, (1 + frame_constant) / 2, frame_constant],
    [-frame_constant, -frame_constant, frame_constant],
])
assert_zero(balanced_frame * balanced_frame.T - algebra.eye(3), 'Balanced-frame orthonormality')
amplitude_q = algebra.symbols('amplitude_q', real=True)
diagonal_correlation = algebra.diag(amplitude_p, -amplitude_p, amplitude_q)
for index in range(3):
    image = diagonal_correlation * balanced_frame[index, :].T
    assert_zero(image.dot(image) - (2 * amplitude_p ** 2 + amplitude_q ** 2) / 3, f'Balanced-frame energy {index + 1}')

mixing_p = algebra.symbols('mixing_p', positive=True)
filter_x = algebra.symbols('filter_x', positive=True)
singlet = algebra.Matrix([0, 1, -1, 0]) / algebra.sqrt(2)
product_vector = algebra.Matrix([1, 0, 0, 0])
quasi_distillable = mixing_p * singlet * singlet.H + (1 - mixing_p) * product_vector * product_vector.H
quasi_alice, quasi_bob, quasi_correlation = readouts(quasi_distillable)
assert_zero(quasi_alice - algebra.Matrix([0, 0, 1 - mixing_p]), 'Quasi-distillable Alice marginal')
assert_zero(quasi_bob - quasi_alice, 'Quasi-distillable symmetry')
assert_zero(quasi_correlation - algebra.diag(-mixing_p, -mixing_p, 1 - 2 * mixing_p), 'Quasi-distillable correlation matrix')
centre_numerator = quasi_bob - quasi_correlation.T * quasi_alice
assert_zero(centre_numerator[2] / (1 - (1 - mixing_p) ** 2) - 2 * (1 - mixing_p) / (2 - mixing_p), 'Quasi-distillable centre')
one_sided_filter = tensor(algebra.diag(algebra.sqrt(filter_x), 1), identity)
one_sided = one_sided_filter * quasi_distillable * one_sided_filter.H
normalization = algebra.trace(one_sided)
assert_zero(normalization - (mixing_p + (2 - mixing_p) * filter_x) / 2, 'One-sided filter normalization')
one_sided /= normalization
one_sided_energy = correlation_energy(readouts(one_sided)[2])
one_sided_formula = 8 * mixing_p * filter_x * ((2 * mixing_p - 1) - (1 - mixing_p) * filter_x) / (mixing_p + (2 - mixing_p) * filter_x) ** 2
assert_zero(one_sided_energy - 1 - one_sided_formula, 'One-sided filtered energy')
assert_zero(algebra.limit(one_sided_energy, filter_x, 0, dir='+') - 1, 'One-sided limiting value')
epsilon = algebra.symbols('epsilon', positive=True)
two_sided_filter = tensor(algebra.diag(epsilon, 1), algebra.diag(epsilon, 1))
two_sided = two_sided_filter * quasi_distillable * two_sided_filter.H
two_sided /= algebra.trace(two_sided)
effective_p = mixing_p / (mixing_p + (1 - mixing_p) * epsilon ** 2)
assert_zero(two_sided - quasi_distillable.subs(mixing_p, effective_p), 'Two-sided effective mixing parameter')
assert_zero(algebra.limit(2 * effective_p ** 2 + (1 - 2 * effective_p) ** 2, epsilon, 0, dir='+') - 3, 'Two-sided limiting squared value')

optimal_denominator = -4 * mixing_p ** 2 + 7 * mixing_p - 2
value_denominator = -3 * mixing_p ** 2 + 6 * mixing_p - 2
optimal_filter = mixing_p * (2 * mixing_p - 1) / optimal_denominator
optimal_gain = 2 * (2 * mixing_p - 1) ** 2 / value_denominator
assert_zero(one_sided_formula.subs(filter_x, optimal_filter) - optimal_gain, 'Quasi-distillable full one-sided optimum')
assert_zero(optimal_gain - one_sided_formula - 2 * (mixing_p * (2 * mixing_p - 1) - optimal_denominator * filter_x) ** 2 / (value_denominator * (mixing_p + (2 - mixing_p) * filter_x) ** 2), 'One-sided optimum square remainder')
assert_zero(optimal_denominator - mixing_p * (2 * mixing_p - 1) - 2 * (1 - mixing_p) * (3 * mixing_p - 1), 'Optimal filter upper endpoint')
transverse_squared = 4 * mixing_p ** 2 * filter_x / (mixing_p + (2 - mixing_p) * filter_x) ** 2
longitudinal = ((2 - 3 * mixing_p) * filter_x - mixing_p) / (mixing_p + (2 - mixing_p) * filter_x)
assert_zero(transverse_squared + longitudinal ** 2 - 1 - 4 * mixing_p * filter_x * ((3 * mixing_p - 2) - 2 * (1 - mixing_p) * filter_x) / (mixing_p + (2 - mixing_p) * filter_x) ** 2, 'Quasi-distillable CHSH transition identity')
transverse_effect = algebra.symbols('transverse_effect', real=True)
effect_longitudinal = algebra.symbols('effect_longitudinal', real=True)
quasi_energy = 1 - 4 * mixing_p + 6 * mixing_p ** 2
general_numerator = (1 - transverse_effect - effect_longitudinal ** 2) * (quasi_energy - (1 - mixing_p) ** 2) + mixing_p ** 2 * transverse_effect + ((1 - mixing_p) + (1 - 2 * mixing_p) * effect_longitudinal) ** 2
assert_zero(algebra.diff(general_numerator, transverse_effect) - 2 * mixing_p * (1 - 2 * mixing_p), 'Off-axis coefficient in one-sided optimum')
sharp_parameter = parameter_t / (2 - parameter_t)
sharp_coherence = 2 * (1 - parameter_t) / (2 - parameter_t)
assert_zero((1 - parameter_t) * (1 - sharp_parameter ** 2) - sharp_coherence ** 2, 'Fully entangled fraction sharpness coherence')
assert_zero((1 + sharp_parameter + (1 - parameter_t) * (1 - sharp_parameter) + 2 * sharp_coherence) / 4 - (1 - parameter_t / 2), 'Fully entangled fraction sharpness overlap')

cosine = algebra.symbols('cosine', real=True)
sine = algebra.symbols('sine', real=True)
pure_family_vector = algebra.Matrix([cosine, 0, 0, sine])
family_projector = pure_family_vector * pure_family_vector.T
family_marginal = algebra.diag(cosine ** 2, sine ** 2)
asymmetric_family = mixing_p * family_projector + (1 - mixing_p) * tensor(family_marginal, identity / 2)
whitening_filter = tensor(algebra.diag(1 / cosine, 1 / sine), identity)
whitened_family = whitening_filter * asymmetric_family * whitening_filter.T / 2
family_bell_vector = algebra.Matrix([1, 0, 0, 1]) / algebra.sqrt(2)
assert_zero(whitened_family - mixing_p * family_bell_vector * family_bell_vector.T - (1 - mixing_p) * algebra.eye(4) / 4, 'Asymmetric family isotropic orbit')
symmetric_family = mixing_p * family_projector + (1 - mixing_p) * tensor(family_marginal, family_marginal)
family_alice, family_bob, family_correlation = readouts(symmetric_family)
assert_zero((family_alice - family_bob).subs(sine ** 2, 1 - cosine ** 2), 'Symmetric family equal marginals')
assert_zero((family_bob - family_correlation.T * family_alice - family_alice * (1 - mixing_p) * (1 - family_alice.dot(family_alice))).subs(sine ** 2, 1 - cosine ** 2), 'Symmetric family centre numerator')
normal_corner, normal_middle, normal_coherence = algebra.symbols('normal_corner normal_middle normal_coherence', real=True)
assert_zero((2 * normal_coherence ** 2 + (normal_corner - normal_middle) ** 2) - (normal_corner + normal_middle) ** 2 - (2 * normal_coherence ** 2 - 4 * normal_corner * normal_middle), 'Symmetric normal-form violation condition')
symmetric_witness_gap = Fraction(1, 4) ** 4 - 4 * Fraction(3, 4) ** 2 * Fraction(199, 40000) * (Fraction(1, 4) + Fraction(3, 4) ** 2 * Fraction(199, 40000))
assert symmetric_witness_gap == Fraction(110232319, 102400000000) > 0

threshold_grid = sorted({Fraction(numerator, divisor) for divisor in range(1, 121) for numerator in range(divisor + 1) if 3 * numerator < 2 * divisor})
for centre in threshold_grid:
    denominator_value = 2 - 2 * centre - centre ** 2
    selected_parameter = centre * (1 - centre) / denominator_value
    assert denominator_value > 0 and 0 <= selected_parameter < 1
    energy = 2 * (1 - centre) * (1 - selected_parameter ** 2) + (1 - centre + centre * selected_parameter) ** 2
    assert energy > 1
    assert (energy - 1) * denominator_value == (2 - 3 * centre) ** 2

mixing_grid = sorted({Fraction(numerator, divisor) for divisor in range(1, 31) for numerator in range(divisor + 1)})
filter_grid = sorted({Fraction(numerator, divisor) for divisor in range(1, 13) for numerator in range(1, divisor + 1)})
for mixing in mixing_grid:
    for filter_value in filter_grid:
        normalization_value = mixing + (2 - mixing) * filter_value
        energy = (8 * mixing ** 2 * filter_value + ((2 - 3 * mixing) * filter_value - mixing) ** 2) / normalization_value ** 2
        difference = 8 * mixing * filter_value * ((2 * mixing - 1) - (1 - mixing) * filter_value) / normalization_value ** 2
        assert energy - 1 == difference
        if mixing <= Fraction(1, 2):
            assert energy <= 1
    if mixing > Fraction(1, 2):
        selected_filter = min(Fraction(1, 2), (2 * mixing - 1) / (2 * (1 - mixing))) if mixing < 1 else Fraction(1)
        assert (2 * mixing - 1) - (1 - mixing) * selected_filter > 0

generator = random.Random(20261105)
density_examples = []
for sample in range(64):
    rank = sample % 4 + 1
    gram_factor = algebra.Matrix(4, rank, lambda row, column: generator.randint(-3, 3) + algebra.I * generator.randint(-3, 3))
    density = gram_factor * gram_factor.H
    assert algebra.trace(density) > 0
    density /= algebra.trace(density)
    density_examples.append(density)
pure_zero = algebra.diag(1, 0)
pure_one = algebra.diag(0, 1)
bell_vector = algebra.Matrix([1, 0, 0, 1]) / algebra.sqrt(2)
density_examples.extend([
    algebra.eye(4) / 4,
    bell_vector * bell_vector.H,
    tensor(pure_zero, identity / 2),
    tensor(pure_zero, pure_one),
    tensor(identity / 2, pure_zero),
    quasi_distillable.subs(mixing_p, algebra.Rational(1, 2)),
])
violating_examples = 0
pure_alice_examples = 0
for density in density_examples:
    alice, bob, correlation = readouts(density)
    alice_squared = alice.dot(alice)
    energy = correlation_energy(correlation)
    assert 0 <= alice_squared <= 1
    if alice_squared == 1:
        pure_alice_examples += 1
        assert energy == bob.dot(bob) and energy <= 1
        continue
    numerator = bob - correlation.T * alice
    centre_squared = algebra.cancel(numerator.dot(numerator) / (1 - alice_squared) ** 2)
    assert 0 <= centre_squared <= 1
    affine_right = algebra.cancel((3 - 2 * alice_squared - energy) / (3 * (1 - alice_squared)))
    assert affine_right >= 0 and centre_squared <= affine_right ** 2
    if energy > 1:
        violating_examples += 1
        allowed_centre = 1 - energy / 3
        assert allowed_centre >= 0 and centre_squared <= allowed_centre ** 2

general_filter_checks = 0
selected_filters = [algebra.Matrix([[2, 1 + algebra.I], [0, 1]]), algebra.Matrix([[1, -1], [algebra.I, 2]])]
for density in density_examples[:12]:
    alice, bob, correlation = readouts(density)
    energy = correlation_energy(correlation)
    for local_filter in selected_filters:
        effect = local_filter.H * local_filter
        effect_scale = algebra.trace(effect) / 2
        effect_vector = algebra.Matrix([algebra.trace(effect * operator) / (2 * effect_scale) for operator in pauli])
        operation = tensor(local_filter, identity)
        filtered_density = operation * density * operation.H
        filtered_density /= algebra.trace(filtered_density)
        direct_energy = correlation_energy(readouts(filtered_density)[2])
        predicted_energy = ((1 - effect_vector.dot(effect_vector)) * (energy - bob.dot(bob)) + (bob + correlation.T * effect_vector).dot(bob + correlation.T * effect_vector)) / (1 + alice.dot(effect_vector)) ** 2
        assert algebra.cancel(algebra.expand(direct_energy - predicted_energy)) == 0
        general_filter_checks += 1

optimal_grid_checks = 0
for mixing in mixing_grid:
    if mixing <= Fraction(1, 2):
        continue
    maximum_denominator = -3 * mixing ** 2 + 6 * mixing - 2
    selected_denominator = -4 * mixing ** 2 + 7 * mixing - 2
    selected_filter = mixing * (2 * mixing - 1) / selected_denominator
    assert maximum_denominator > 0 and selected_denominator > 0 and 0 < selected_filter <= 1
    maximum_gain = 2 * (2 * mixing - 1) ** 2 / maximum_denominator
    for filter_value in filter_grid:
        observed_gain = 8 * mixing * filter_value * ((2 * mixing - 1) - (1 - mixing) * filter_value) / (mixing + (2 - mixing) * filter_value) ** 2
        assert observed_gain <= maximum_gain
        optimal_grid_checks += 1

exact_centre = Fraction(199, 300)
exact_denominator = 2 - 2 * exact_centre - exact_centre ** 2
exact_s = exact_centre * (1 - exact_centre) / exact_denominator
exact_energy = 2 * (1 - exact_centre) * (1 - exact_s ** 2) + (1 - exact_centre + exact_centre * exact_s) ** 2
assert exact_centre > Fraction(33, 50)
assert exact_s == Fraction(20099, 20999) and exact_energy == Fraction(21008, 20999)
print(json.dumps({
    'status': 'pass',
    'symbolic_checks': symbolic_checks,
    'symbolic_check_count': len(symbolic_checks),
    'general_complex_filter_checks': general_filter_checks,
    'one_sided_optimality_grid_pairs': optimal_grid_checks,
    'symmetric_hidden_violation_witness': {'mixing': '1/4', 'cos_2theta': '99/100', 'centres': '297/400', 'squared_gap': str(symmetric_witness_gap)},
    'threshold_parameters': {'count': len(threshold_grid), 'denominators': [1, 120], 'range': '0 <= t < 2/3', 'arithmetic': 'exact rational'},
    'quasi_distillable_grid': {'mixing_parameters': len(mixing_grid), 'filter_parameters': len(filter_grid), 'pairs': len(mixing_grid) * len(filter_grid), 'arithmetic': 'exact rational'},
    'density_matrix_examples': {'count': len(density_examples), 'ranks': [1, 2, 3, 4], 'construction': '64 normalized complex rational Gram matrices and 6 named endpoint controls', 'seed': 20261105, 'pure_Alice_marginal_controls': pure_alice_examples, 'with_F3_above_one': violating_examples, 'bounds': ['affine purity bound', 'centre-only F3 bound']},
    'decimal_cutoff_witness': {'centre': str(exact_centre), 'D': str(exact_denominator), 's': str(exact_s), 'F3_squared': str(exact_energy)},
    'coverage': {'all_parameter_statements': 'written proofs in note.tex', 'formal_declarations': {'SteeringEllipsoidFThreeThreshold.result': 'universal F3 bound and violating witnesses below 2/3, Bob centre', 'SteeringEllipsoidCHSH.result': 'universal CHSH bound with sharp fixed-centre supremum, Alice centre, beta=2B', 'SteeringEllipsoidFullyEntangledFraction.result': 'universal fully entangled fraction bound with attaining witnesses, Alice centre'}, 'finite_checks': 'the exact identities and ranges listed above'},
}, indent=2, sort_keys=True))
