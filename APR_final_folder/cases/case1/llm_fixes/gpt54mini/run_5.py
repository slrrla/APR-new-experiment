from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate, CCXGate

qc = QuantumCircuit(3)

cx_gate = CXGate()
cx_gate.label = "Label"
qc.append(cx_gate, [0, 1])

ccx_gate = CCXGate()
ccx_gate.label = "Label"
qc.append(ccx_gate, [0, 1, 2])
