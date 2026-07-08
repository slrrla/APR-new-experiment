from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta1 = Parameter('θ1')

subcircuit = QuantumCircuit(1, name="ry_theta")
subcircuit.ry(theta1, 0)

controlled_gate = subcircuit.to_gate().control(4, ctrl_state=0)

qc = QuantumCircuit(5)
qc.append(controlled_gate, [0, 1, 2, 3, 4])

qc.draw("mpl")
