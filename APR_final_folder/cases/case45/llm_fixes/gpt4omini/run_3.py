from qiskit.circuit import Parameter
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn, Z
from qiskit.opflow.gradients import Gradient
from qiskit import QuantumCircuit, transpile

# Create an ansatz with the desired number of qubits
ansatz = RealAmplitudes(num_qubits=1, reps=1)

# Create a quantum circuit to include measurement
qc = QuantumCircuit(ansatz.num_qubits)
qc.append(ansatz, range(ansatz.num_qubits))
qc.measure_all()  # Add measurement to all qubits

# Convert the circuit to a CircuitStateFn with an observable
observable = Z  # Using Pauli Z observable for measurement
state_fn = CircuitStateFn(qc, is_measurement=True)

for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(state_fn)
    print(f"{method} is ok")