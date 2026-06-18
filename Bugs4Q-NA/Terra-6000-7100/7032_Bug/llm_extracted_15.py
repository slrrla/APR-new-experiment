from qiskit.circuit import Parameter
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn
from qiskit.opflow.gradients import Gradient

# Define the ansatz circuit with parameters
num_params = len(RealAmplitudes(num_qubits=1, reps=1).parameters)
parameters = [Parameter(f'theta_{i}') for i in range(num_params)]
ansatz = RealAmplitudes(num_qubits=1, reps=1)

# Wrap the ansatz with its parameters
circuit = ansatz.bind_parameters(parameters)

for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(CircuitStateFn(circuit))
    print(f"{method} is ok")