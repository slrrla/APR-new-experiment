
from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.circuit.library import RYGate

theta1 = Parameter('theta1')

qc = QuantumCircuit(5)

# Build a controlled RY gate with 4 controls (ctrl_state=0)
cRY = RYGate(theta1).control(4, ctrl_state=0, label='cRY')

# Append the controlled gate: controls on qubits 0..3, target on qubit 4
qc.append(cRY, qargs=[0, 1, 2, 3, 4])

qc.draw("mpl")
