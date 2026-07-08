from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate, CCXGate

qc = QuantumCircuit(3)

cx_gate = CXGate().control(1)  # or use a controlled gate construction if needed
qc.append(cx_gate, [0, 1])

ccx_gate = CCXGate()
qc.append(ccx_gate, [0, 1, 2])
