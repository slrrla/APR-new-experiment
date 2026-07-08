from qiskit.circuit import Parameter
from qiskit.circuit.library import RealAmplitudes
from qiskit.quantum_info import Statevector
from qiskit.opflow import CircuitStateFn
from qiskit.opflow.gradients import Gradient

# Create an ansatz circuit
ansatz = RealAmplitudes(num_qubits=1, reps=1)

# Convert the ansatz to a state function
circuit_state_fn = CircuitStateFn(ansatz)

# Compute gradients using different methods
for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(circuit_state_fn)
    print(f"{method} is ok")