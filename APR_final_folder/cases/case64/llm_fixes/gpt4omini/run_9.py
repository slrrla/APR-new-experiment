from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta1 = Parameter('θ1')

qc = QuantumCircuit(5)
qc.ry(theta1, 4)

# Add a controlled version of the RY gate on qubit 4 controlled by qubit 0
qc.append(qc.ry(theta1).control(1), [0, 4])

qc.draw("mpl")