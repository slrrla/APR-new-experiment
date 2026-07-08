from qiskit import QuantumCircuit
from qiskit.extensions import HGate, CXGate
import qiskit.quantum_info as qi

# Create a quantum circuit
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# Draw the circuit (no issues with the below line)
qc.draw('mpl')

# This line correctly creates an operator for the Hadamard gate
hadamard_operator = qi.Operator.from_label('H')

# To create an operator for the CX gate, we need to create a circuit and convert it to an operator
cx_circuit = QuantumCircuit(2)
cx_circuit.cx(0, 1)
cx_operator = qi.Operator(cx_circuit)

# Print the operators for verification
print("Hadamard Operator:", hadamard_operator)
print("CX Operator:", cx_operator)