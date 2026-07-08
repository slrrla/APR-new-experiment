from qiskit.circuit import Parameter
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn
from qiskit.opflow.gradients import Gradient

# Define parameters for the ansatz
theta = Parameter('θ')
ansatz = RealAmplitudes(num_qubits=1, reps=1, parameters=[theta])

for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(CircuitStateFn(ansatz.bind_parameters({theta: 0.5})))  # Bind a value to the parameter
    print(f"{method} is ok")