from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta1 = Parameter('θ1')

qc = QuantumCircuit(5)

# Create the target rotation gate
ry_gate = QuantumCircuit(1)
ry_gate.ry(theta1, 0)

# Convert the single-qubit circuit to a gate and then add 4 controls
cry_gate = ry_gate.to_gate().control(4, ctrl_state='0000')

# Apply to qubits 0-3 as controls and qubit 4 as target
qc.append(cry_gate, [0, 1, 2, 3, 4])

qc.draw("mpl")