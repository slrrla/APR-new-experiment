from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate, CCXGate

qc = QuantumCircuit(3)

# Standard CX and CCX usage
qc.cx(0, 1)
qc.ccx(0, 1, 2)

print(qc)


from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate, CCXGate

qc = QuantumCircuit(3)

cx_gate = CXGate().to_mutable()
cx_gate.label = "Label"
qc.append(cx_gate, [0, 1])

ccx_gate = CCXGate().to_mutable()
ccx_gate.label = "Label"
qc.append(ccx_gate, [0, 1, 2])

print(qc)