from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator

# Create a quantum circuit with 2 qubits
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# Draw the circuit
qc.draw('mpl')

# Create an operator for the single-qubit gate 'H'
h_operator = Operator.from_label('H')

# Create an operator for the two-qubit gate 'CX' using the quantum circuit
cx_operator = Operator(qc.to_gate(label='CX', num_qubits=2, qubits=[0, 1]))

# Output the operators
print("H Operator:", h_operator)
print("CX Operator:", cx_operator)