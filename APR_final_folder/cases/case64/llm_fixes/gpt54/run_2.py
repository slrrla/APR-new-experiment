from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta1 = Parameter('θ1')

qc = QuantumCircuit(5)

base = QuantumCircuit(1)
base.ry(theta1, 0)

controlled_ry = base.to_gate().control(4, ctrl_state='0000')
qc.append(controlled_ry, [0, 1, 2, 3, 4])

qc.draw("mpl")
