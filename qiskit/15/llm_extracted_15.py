from qiskit.circuit import Parameter
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitSampler
from qiskit.opflow.gradients import Gradient
from qiskit.primitives import Sampler

ansatz = RealAmplitudes(num_qubits=1, reps=1)
sampler = Sampler()  # Ensure to define a sampler for measurement
for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(ansatz)  # Use ansatz directly, not CircuitStateFn
    print(f"{method} is ok")
