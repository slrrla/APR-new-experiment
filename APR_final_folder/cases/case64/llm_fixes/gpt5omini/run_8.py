
from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.circuit.library import RYGate

theta1 = Parameter('θ1')

# base RY gate (parameterized)
ry = RYGate(theta1)

# create a 4-controlled RY gate (controls will be qubits 0..3, target qubit 4)
# ctrl_state=0 means the gate fires when all control qubits are in state '0000'
controlled_ry = ry.control(4, ctrl_state=0)

qc = QuantumCircuit(5)
# append controlled gate: controls [0,1,2,3], target [4]
qc.append(controlled_ry, [0, 1, 2, 3, 4])

qc.draw("mpl")
