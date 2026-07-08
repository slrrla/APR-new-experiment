from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.circuit.library import RYGate

theta1 = Parameter('θ1')

qc = QuantumCircuit(5)

cry = RYGate(theta1).control(4, ctrl_state='0000')
qc.append(cry, [0, 1, 2, 3, 4])

qc.draw("mpl")
