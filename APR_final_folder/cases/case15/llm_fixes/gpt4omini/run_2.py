from qiskit.circuit import Parameter
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn
from qiskit.opflow.gradients import Gradient
from qiskit.quantum_info import Statevector

# Define the ansatz
ansatz = RealAmplitudes(num_qubits=1, reps=1)

# Create a parameterized circuit
params = ansatz.parameters
circuit = ansatz.bind_parameters({params[0]: 0.5})  # Example parameter binding

# Convert the circuit to a state function
state_fn = CircuitStateFn(circuit)

# Compute gradients
for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(state_fn)
    print(f"{method} is ok")