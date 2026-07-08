from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta1 = Parameter('θ1')

qc = QuantumCircuit(5)

# Base parametrized gate on the target qubit
ry_gate = QuantumCircuit(1)
ry_gate.ry(theta1, 0)

# Convert the single-qubit RY instruction into a 4-control gate
controlled_ry = ry_gate.to_gate().control(num_ctrl_qubits=4, ctrl_state=0)

# Append it to the circuit:
# qubits 0-3 are controls, qubit 4 is the target
qc.append(controlled_ry, [0, 1, 2, 3, 4])

qc.draw("mpl")