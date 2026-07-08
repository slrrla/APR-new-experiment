from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)

# Controlled-X with control state |0> on qubit 0 controlling qubit 1
cx_gate = XGate().control(1, ctrl_state=0)
cx_gate.label = "Label"
qc.append(cx_gate, [0, 1])

# Toffoli-like gate with explicit control state on the two controls
ccx_gate = XGate().control(2, ctrl_state=1)
ccx_gate.label = "Label"
qc.append(ccx_gate, [0, 1, 2])

print(qc)