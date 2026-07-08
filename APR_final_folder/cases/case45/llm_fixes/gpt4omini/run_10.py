from qiskit.circuit import Parameter
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn
from qiskit.opflow.gradients import Gradient
from qiskit.circuit import QuantumCircuit

# Create the ansatz circuit
ansatz = RealAmplitudes(num_qubits=1, reps=1)

# Construct a circuit state function
circuit_state = CircuitStateFn(ansatz)

# Compute gradients using different methods
for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(circuit_state)
    print(f"{method} is ok")