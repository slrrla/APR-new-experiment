from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta1 = Parameter('θ1')

qc = QuantumCircuit(5)
qc.ry(theta1, 4)  # Apply ry gate to qubit 4
qc.cx(0, 4)  # Create a controlled-X (CNOT) where qubit 0 controls qubit 4

qc.draw("mpl")