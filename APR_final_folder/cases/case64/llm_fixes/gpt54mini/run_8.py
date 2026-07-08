from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta1 = Parameter('θ1')

# 4 control qubits + 1 target qubit = 5 qubits total
qc = QuantumCircuit(5)

# Build a controlled-RY gate with 4 controls and open नियंत्रण state 0000
cry = QuantumCircuit(1)
cry.ry(theta1, 0)

controlled_ry = cry.to_gate().control(4, ctrl_state=0)

# Append to all 5 qubits: qubits 0-3 are controls, qubit 4 is target
qc.append(controlled_ry, [0, 1, 2, 3, 4])

qc.draw("mpl")