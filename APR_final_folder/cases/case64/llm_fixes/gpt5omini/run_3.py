
from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.circuit.library import RYGate

theta1 = Parameter('θ1')

qc = QuantumCircuit(5)

# create a controlled-RY (one control qubit). ctrl_state=0 makes it fire when the control is |0>.
cry = RYGate(theta1).control(1, ctrl_state=0)

# append the controlled gate with qubit order [control, target]
qc.append(cry, [0, 4])

qc.draw("mpl")
