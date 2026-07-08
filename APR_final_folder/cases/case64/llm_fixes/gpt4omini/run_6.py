from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta1 = Parameter('θ1')

qc = QuantumCircuit(5)
qc.ry(theta1, 4)  # Apply Ry gate on qubit 4
qc.cry(theta1, 0, 4)  # Apply controlled Ry gate with control on qubit 0 and target on qubit 4

qc.draw("mpl")