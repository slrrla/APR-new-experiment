
from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)

# CNOT with control active on |0> and labelled
cx_zero = XGate().control(1, ctrl_state='0', label='Label')
qc.append(cx_zero, [0, 1])

# Toffoli (two controls) with ctrl_state='11' (equivalent to default) and labelled
ccx = XGate().control(2, ctrl_state='11', label='Label')
qc.append(ccx, [0, 1, 2])
