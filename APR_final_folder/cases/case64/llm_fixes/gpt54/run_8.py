qc = QuantumCircuit(5)
qc.ry(theta1, 4)


qc.control(4, ctrl_state=0)


from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.circuit.library import RYGate

theta1 = Parameter('θ1')

# 4 control qubits (0,1,2,3) + 1 target qubit (4)
qc = QuantumCircuit(5)

# Create a 4-controlled RY gate with open controls (all controls on |0>)
mc_ry = RYGate(theta1).control(4, ctrl_state='0000')

# Append to the circuit: controls first, then target
qc.append(mc_ry, [0, 1, 2, 3, 4])

qc.draw("mpl")