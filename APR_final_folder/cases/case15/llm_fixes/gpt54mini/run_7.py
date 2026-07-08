from qiskit.circuit.library import RealAmplitudes
from qiskit.quantum_info import SparsePauliOp
from qiskit.primitives import StatevectorEstimator
from qiskit_algorithms.gradients import ParamShiftEstimatorGradient, LinCombEstimatorGradient, FiniteDiffEstimatorGradient

# Parameterized ansatz
ansatz = RealAmplitudes(num_qubits=1, reps=1)

# Example observable for expectation-value gradients
observable = SparsePauliOp.from_list([("Z", 1.0)])

# Primitive-backed gradient objects
estimator = StatevectorEstimator()

gradients = {
    "param_shift": ParamShiftEstimatorGradient(estimator),
    "fin_diff": FiniteDiffEstimatorGradient(estimator),
    "lin_comb": LinCombEstimatorGradient(estimator),
}

for method, grad in gradients.items():
    # Compute gradient of <Z> wrt ansatz parameters at a sample point
    values = [0.1] * ansatz.num_parameters
    result = grad.run([ansatz], [observable], [values]).result()
    print(f"{method} is ok, gradient = {result.gradients[0]}")