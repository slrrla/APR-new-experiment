from qiskit.circuit.library import RealAmplitudes
from qiskit.primitives import Estimator
from qiskit.quantum_info import SparsePauliOp
from qiskit_algorithms.gradients import ParamShiftEstimatorGradient, FiniteDiffEstimatorGradient, LinCombEstimatorGradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)
params = list(ansatz.parameters)
observable = SparsePauliOp.from_list([("Z", 1.0)])
estimator = Estimator()

gradients = {
    "param_shift": ParamShiftEstimatorGradient(estimator),
    "fin_diff": FiniteDiffEstimatorGradient(estimator),
    "lin_comb": LinCombEstimatorGradient(estimator),
}

for method, grad in gradients.items():
    result = grad.run(ansatz, observable, [params]).result()
    print(f"{method} is ok")
