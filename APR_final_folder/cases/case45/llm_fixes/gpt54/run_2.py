from qiskit.circuit.library import RealAmplitudes
from qiskit.quantum_info import SparsePauliOp
from qiskit.primitives import StatevectorEstimator
from qiskit_algorithms.gradients import ParamShiftEstimatorGradient, LinCombEstimatorGradient, FiniteDiffEstimatorGradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)
observable = SparsePauliOp.from_list([("Z", 1.0)])
estimator = StatevectorEstimator()

gradients = {
    "param_shift": ParamShiftEstimatorGradient(estimator),
    "fin_diff": FiniteDiffEstimatorGradient(estimator),
    "lin_comb": LinCombEstimatorGradient(estimator),
}

for method, grad in gradients.items():
    job = grad.run(
        circuits=[ansatz],
        observables=[observable],
        parameter_values=[[0.0] * ansatz.num_parameters],
    )
    result = job.result()
    print(f"{method} is ok")
