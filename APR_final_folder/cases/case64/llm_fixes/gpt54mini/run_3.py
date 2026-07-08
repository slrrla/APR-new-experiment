from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta1 = Parameter('θ1')

# Create the base 1-qubit rotation as a gate
base = QuantumCircuit(1)
base.ry(theta1, 0)
gate = base.to_gate()

# Create a 4-controlled version with control state 0000
cgate = gate.control(4, ctrl_state=0)

# 5 controls + 1 target = 6 qubits total
qc = QuantumCircuit(6)
qc.append(cgate, [0, 1, 2, 3, 4, 5])

qc.draw("mpl")
