from qiskit.circuit import Parameter
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn
from qiskit.opflow.gradients import Gradient

# Create an ansatz with one qubit and one repetition
ansatz = RealAmplitudes(num_qubits=1, reps=1)

# Create a circuit from the ansatz
circuit = ansatz.bind_parameters([Parameter('θ')])

# Calculate gradients using different methods
for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(CircuitStateFn(circuit))
    print(f"{method} is ok")