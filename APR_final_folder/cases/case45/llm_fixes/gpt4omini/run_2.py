from qiskit.circuit import Parameter
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn, StateFn
from qiskit.opflow.gradients import Gradient
from qiskit.quantum_info import Statevector

# Create the ansatz circuit
ansatz = RealAmplitudes(num_qubits=1, reps=1)

# Create a state function from the ansatz
state_vector = Statevector(ansatz)
circuit_state_fn = CircuitStateFn(state_vector)

# Compute gradients using different methods
for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(circuit_state_fn)
    print(f"{method} is ok")