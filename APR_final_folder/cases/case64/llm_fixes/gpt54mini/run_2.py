from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta1 = Parameter('θ1')

qc = QuantumCircuit(5)

# Build the target operation as a 1-qubit circuit and convert it to a gate
target = QuantumCircuit(1)
target.ry(theta1, 0)
gate = target.to_gate(label='RY')

# Create a 4-controlled version with open नियंत्रण state 0
cgate = gate.control(4, ctrl_state=0)

# Append to the full circuit:
# 4 control qubits: 0,1,2,3 and target qubit: 4
qc.append(cgate, [0, 1, 2, 3, 4])

qc.draw("mpl")
