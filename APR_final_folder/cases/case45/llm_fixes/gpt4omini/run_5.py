from qiskit.circuit import Parameter
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn
from qiskit.opflow.gradients import Gradient

# Define a parameter for the ansatz
theta = Parameter('θ')
ansatz = RealAmplitudes(num_qubits=1, reps=1)
ansatz = ansatz.bind_parameters({ansatz.parameters[0]: theta})

# Calculate gradients for different methods
for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(CircuitStateFn(ansatz))
    print(f"{method} is ok")