from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta1 = Parameter('θ1')

qc = QuantumCircuit(5)
qc.ry(theta1, 4)  # Apply rotation around the y-axis to qubit 4
qc.cx(0, 4)  # Apply a controlled-X (CNOT) gate from qubit 0 to qubit 4

qc.draw("mpl")