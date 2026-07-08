from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta1 = Parameter('θ1')

qc = QuantumCircuit(5)
qc.ry(theta1, 4)  # Apply ry to qubit 4
qc.c_ry(theta1, 0, 4)  # Apply controlled ry from qubit 0 to qubit 4

qc.draw("mpl")