from qiskit.circuit.library import RealAmplitudes
from qiskit.primitives import StatevectorEstimator
from qiskit_algorithms.gradients import ParamShiftEstimatorGradient, LinCombEstimatorGradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)

estimator = StatevectorEstimator()

for grad_cls, method in [
    (ParamShiftEstimatorGradient, "param_shift"),
    (LinCombEstimatorGradient, "lin_comb"),
]:
    grad = grad_cls(estimator)
    print(f"{method} is ok")
