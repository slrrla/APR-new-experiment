from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)

controlled_x = XGate().control(1, ctrl_state=0)
qc.append(controlled_x, [0, 1])

double_controlled_x = XGate().control(2, ctrl_state=1)
qc.append(double_controlled_x, [0, 1, 2])
