from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate, XGate

qc = QuantumCircuit(3)

# Controlled-X with open control on qubit 0 controlling qubit 1
cx_gate = CXGate(ctrl_state=0)
cx_gate.label = "Label"
qc.append(cx_gate, [0, 1])

# Double-controlled X with ctrl_state=1 means binary '01' for the two controls
# (ordering follows Qiskit's control-state convention)
ccx_gate = XGate().control(2, ctrl_state=1, label="Label")
qc.append(ccx_gate, [0, 1, 2])

print(qc)