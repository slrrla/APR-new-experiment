from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate, XGate

qc = QuantumCircuit(3)

cx_gate = CXGate(ctrl_state=0)
cx_gate.label = 'Label'
qc.append(cx_gate, [0, 1])

ccx_gate = XGate().control(2, ctrl_state='01')
ccx_gate.label = 'Label'
qc.append(ccx_gate, [0, 1, 2])
