from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate, CCXGate

qc = QuantumCircuit(3)

# Controlled-X with custom control state and label
cx_gate = CXGate(ctrl_state=0).to_mutable()
cx_gate.label = "Label"
qc.append(cx_gate, [0, 1])

# Double-controlled-X with custom control state and label
ccx_gate = CCXGate(ctrl_state=1).to_mutable()
ccx_gate.label = "Label"
qc.append(ccx_gate, [0, 1, 2])

print(qc)