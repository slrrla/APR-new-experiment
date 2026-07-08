
from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.circuit.library import RYGate

theta1 = Parameter('θ1')

qc = QuantumCircuit(5)

# create a controlled RY gate with 4 control qubits (ctrl_state=0)
ry = RYGate(theta1)
c_ry = ry.control(4, ctrl_state=0)

# append the controlled gate: controls first (0..3) then the target (4)
qc.append(c_ry, qargs=[0, 1, 2, 3, 4])

qc.draw("mpl")
