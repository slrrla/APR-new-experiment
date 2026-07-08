from qiskit import QuantumCircuit
import qiskit.quantum_info as qi

# Create a quantum circuit with 2 qubits
qc = QuantumCircuit(2)

# Add gates to the circuit
qc.h(0)
qc.cx(0, 1)

# Draw the circuit
qc.draw('mpl')

# Create an operator for the Hadamard gate
hadamard_operator = qi.Operator.from_label('H')

# Create an operator for the CX gate using the quantum circuit's unitary
cx_operator = qi.Operator(qc.to_gate('cx', 0, 1).to_matrix())

# Display the operators
print("Hadamard operator:\n", hadamard_operator)
print("CX operator:\n", cx_operator)