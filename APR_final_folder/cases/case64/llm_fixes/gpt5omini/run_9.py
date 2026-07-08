
from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.circuit.library import RYGate

theta1 = Parameter('θ1')

qc = QuantumCircuit(5)

# build a 4-controlled RY gate (controls on qubits 0..3, target on qubit 4)
controlled_ry = RYGate(theta1).control(num_ctrl_qubits=4, ctrl_state=0)

# append it to the circuit: qargs must list controls first then target
qc.append(controlled_ry, qargs=[0, 1, 2, 3, 4])

qc.draw("mpl")
