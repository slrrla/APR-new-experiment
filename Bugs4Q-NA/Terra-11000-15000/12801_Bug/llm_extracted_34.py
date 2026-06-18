from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta1 = Parameter('θ1')

qc = QuantumCircuit(5)
qc.ry(theta1, 4)  # Add RY gate on qubit 4
qc.c_ry(theta1, 0, 4)  # Create a controlled RY gate with qubit 0 controlling qubit 4

qc.draw("mpl")