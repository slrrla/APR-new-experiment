
from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta1 = Parameter('θ1')

qc = QuantumCircuit(5)
qc.cry(theta1, 0, 4)   # control qubit 0, target qubit 4
qc.draw("mpl")
