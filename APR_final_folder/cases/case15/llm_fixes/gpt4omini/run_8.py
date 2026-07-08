from qiskit.circuit import Parameter
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn, StateFn
from qiskit.opflow.gradients import Gradient
from qiskit.primitives import Sampler
from qiskit.quantum_info import Pauli

# Define the ansatz with a parameter
param = Parameter('θ')
ansatz = RealAmplitudes(num_qubits=1, reps=1)

# Associate the ansatz with a measurement observable (e.g., Pauli Z)
observable = Pauli("Z")
state_fn = CircuitStateFn(ansatz.bind_parameters({param: 0}))

# Create a sampler for measurements
sampler = Sampler()

# Calculate gradients for different methods
for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(state_fn)
    print(f"{method} is ok")