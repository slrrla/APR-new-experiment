from qiskit.circuit import Parameter
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn, StateFn
from qiskit.opflow.gradients import Gradient

# Define the ansatz
ansatz = RealAmplitudes(num_qubits=1, reps=1)

# Create a CircuitStateFn for the ansatz
circuit_state_fn = CircuitStateFn(ansatz)

# Calculate gradients using different methods
for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(StateFn(circuit_state_fn))
    print(f"{method} is ok")