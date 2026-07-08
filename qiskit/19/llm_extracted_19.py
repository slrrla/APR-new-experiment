from qiskit import QuantumCircuit
import qiskit.quantum_info as qi

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)
qc.cx(0, 1)  # Create the CNOT gate

# Get the operator from the quantum circuit
cnot_operator = qi.Operator(qc)

# Draw the circuit for visualization
qc.draw('mpl')

# Now you can use the operator created
print(cnot_operator)
