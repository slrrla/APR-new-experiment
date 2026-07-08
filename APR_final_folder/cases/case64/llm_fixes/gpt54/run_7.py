qc.ry(theta1, 4)


qc.control(4, ctrl_state=0)


from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta1 = Parameter("θ1")

qc = QuantumCircuit(5)

# Apply a 4-controlled RY to target qubit 4, controlled by qubits 0,1,2,3.
# ctrl_state='0000' means all controls are open-controls on |0>.
qc.mcry(theta1, [0, 1, 2, 3], 4, ctrl_state="0000")

qc.draw("mpl")