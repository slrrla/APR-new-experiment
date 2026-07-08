from qiskit.circuit.library import RealAmplitudes
from qiskit.quantum_info import SparsePauliOp
from qiskit.primitives import StatevectorEstimator
from qiskit_algorithms.gradients import ParamShiftEstimatorGradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)
observable = SparsePauliOp.from_list([("Z", 1.0)])

estimator = StatevectorEstimator()
gradient = ParamShiftEstimatorGradient(estimator)

job = gradient.run([ansatz], [observable], parameter_values=[[]])
print("param_shift is ok")
