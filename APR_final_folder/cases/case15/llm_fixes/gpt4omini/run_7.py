from qiskit.circuit import Parameter
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn
from qiskit.opflow.gradients import Gradient
from qiskit.quantum_info import Statevector

ansatz = RealAmplitudes(num_qubits=1, reps=1)

# Create a parameterized circuit and generate a state vector
qc = ansatz.bind_parameters([0.0])  # Initialize parameters arbitrarily

# Convert the circuit to a CircuitStateFn
state_fn = CircuitStateFn(Statevector.from_dict(qc))

for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(state_fn)
    print(f"{method} is ok")