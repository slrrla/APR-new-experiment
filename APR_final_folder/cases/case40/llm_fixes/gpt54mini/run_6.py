from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator

# Create a 2-qubit circuit
qc = QuantumCircuit(2)

# Prepare |0> on qubit 0 (default state) and |1> on qubit 1
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT with qubit 0 as control and qubit 1 as target
qc.cx(0, 1)

# Apply Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Get the unitary matrix directly
unitary = Operator(qc).data

print(qc.draw())
print(unitary)


    from qiskit_aer import AerSimulator