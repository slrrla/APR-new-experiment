from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.circuit.library import RYGate

theta1 = Parameter('θ1')

qc = QuantumCircuit(5)

# Build a controlled RY gate with 4 controls and open control state |0000>
cry = RYGate(theta1).control(4, ctrl_state=0)

# Apply it to qubits 0, 1, 2, 3 as controls and qubit 4 as target
qc.append(cry, [0, 1, 2, 3, 4])

qc.draw("mpl")
