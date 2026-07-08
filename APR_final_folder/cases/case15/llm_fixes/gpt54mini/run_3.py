from qiskit.circuit.library import RealAmplitudes
from qiskit.quantum_info import SparsePauliOp
from qiskit.primitives import Estimator
from qiskit.algorithms.gradients import ParamShiftEstimatorGradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)
observable = SparsePauliOp.from_list([("Z", 1.0)])

estimator = Estimator()
gradient = ParamShiftEstimatorGradient(estimator)

print("Gradient setup is ok")
