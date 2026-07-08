from qiskit.circuit.library import RealAmplitudes
from qiskit.quantum_info import SparsePauliOp
from qiskit.primitives import StatevectorEstimator
from qiskit_algorithms.gradients import ParamShiftEstimatorGradient, FiniteDiffEstimatorGradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)
observable = SparsePauliOp.from_list([("Z", 1.0)])
estimator = StatevectorEstimator()

parameter_values = [[0.1, 0.2]]

gradients = {
    "param_shift": ParamShiftEstimatorGradient(estimator),
    "fin_diff": FiniteDiffEstimatorGradient(estimator),
}

for method, grad in gradients.items():
    job = grad.run(
        circuits=[ansatz],
        observables=[observable],
        parameter_values=parameter_values,
    )
    result = job.result()
    print(f"{method} is ok: {result.gradients}")
