from qiskit.circuit import Parameter
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn, Z
from qiskit.opflow.gradients import Gradient

# Define the ansatz
num_qubits = 1
ansatz = RealAmplitudes(num_qubits=num_qubits, reps=1)

# Define an operator (observable) for gradient calculation
observable = Z ^ num_qubits  # For a single qubit, we can use the Z operator

# Calculate the gradient for different methods
for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(CircuitStateFn(ansatz), observable)
    print(f"{method} is ok")