from qiskit.circuit import Parameter
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn
from qiskit.opflow.gradients import Gradient

# Create a parameterized ansatz
ansatz = RealAmplitudes(num_qubits=1, reps=1)

# Extract parameters from the ansatz
params = ansatz.parameters

# Iterate over different gradient methods
for method in ['param_shift', 'fin_diff', 'lin_comb']:
    # Create a CircuitStateFn with parameters
    grad = Gradient(method).convert(CircuitStateFn(ansatz.bind_parameters(params)))
    print(f"{method} is ok")