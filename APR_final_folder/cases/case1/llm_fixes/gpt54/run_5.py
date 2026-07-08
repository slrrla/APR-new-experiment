from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate, CCXGate

qc = QuantumCircuit(3)

cx_gate = CXGate(ctrl_state=0, label='Label')
qc.append(cx_gate, [0, 1])

ccx_gate = CCXGate(ctrl_state=1, label='Label')
qc.append(ccx_gate, [0, 1, 2])
