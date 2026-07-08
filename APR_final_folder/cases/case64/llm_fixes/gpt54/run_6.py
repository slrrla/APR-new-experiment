from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.circuit.library import RYGate

theta1 = Parameter('θ1')

# 4 control qubits (0,1,2,3) and 1 target qubit (4)
qc = QuantumCircuit(5)

# Create a 4-controlled RY gate with open controls (control state = 0000)
mcry = RYGate(theta1).control(num_ctrl_qubits=4, ctrl_state='0000')

# Append to the circuit: controls first, then target
qc.append(mcry, [0, 1, 2, 3, 4])

qc.draw("mpl")