from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta1 = Parameter('θ1')

# 4 controls + 1 target
qc = QuantumCircuit(5)

# Create a controlled-RY gate with 4 controls
cry_gate = QuantumCircuit(1)
cry_gate.ry(theta1, 0)
cry_gate = cry_gate.to_gate().control(4, ctrl_state='0000')

# Append it: qubits 0-3 are controls, qubit 4 is target
qc.append(cry_gate, [0, 1, 2, 3, 4])

qc.draw("mpl")