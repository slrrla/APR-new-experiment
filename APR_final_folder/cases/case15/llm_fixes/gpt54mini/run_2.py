from qiskit.circuit.library import RealAmplitudes
from qiskit.quantum_info import Statevector
from qiskit_algorithms.gradients import ParamShiftEstimatorGradient, FiniteDiffEstimatorGradient, LinCombEstimatorGradient

ansatz = RealAmplitudes(num_qubits=1, reps=1)

# These gradient classes are intended to work with primitives (Estimator) workflows,
# not opflow CircuitStateFn.
print("Use primitives-based gradient classes instead of opflow.")
