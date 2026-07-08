from qiskit.circuit import Parameter
from qiskit.circuit.library import RealAmplitudes
from qiskit.opflow import CircuitStateFn
from qiskit.opflow.gradients import Gradient
from qiskit.quantum_info import Statevector
from qiskit import QuantumCircuit

# Create ansatz
ansatz = RealAmplitudes(num_qubits=1, reps=1)

# Convert to QuantumCircuit if needed
qc = QuantumCircuit(ansatz.num_qubits)
qc.append(ansatz, range(ansatz.num_qubits))

# Calculate gradients
for method in ['param_shift', 'fin_diff', 'lin_comb']:
    grad = Gradient(method).convert(CircuitStateFn(qc))
    print(f"{method} is ok")