from qiskit import QuantumCircuit
import qiskit.quantum_info as qi

# Create a QuantumCircuit
qc = QuantumCircuit(2)

# Apply gates
qc.h(0)
qc.cx(0, 1)

# Draw the circuit
qc.draw('mpl')

# Create the Hadamard operator
hadamard_op = qi.Operator.from_label('H')

# Create the CNOT operator using a direct approach
cnot_op = qi.Operator(qc.to_gate(label='CX'))

print("Hadamard Operator:")
print(hadamard_op)

print("CNOT Operator:")
print(cnot_op)