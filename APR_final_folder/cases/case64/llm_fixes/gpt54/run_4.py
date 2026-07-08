from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta1 = Parameter('θ1')

sub = QuantumCircuit(1)
sub.ry(theta1, 0)

controlled_sub = sub.to_gate().control(4, ctrl_state='0000')

qc = QuantumCircuit(5)
qc.append(controlled_sub, [0, 1, 2, 3, 4])

qc.draw("mpl")
