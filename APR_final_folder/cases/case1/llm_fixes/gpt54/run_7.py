from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)

# Custom CX-like gate with one control and ctrl_state=0
cx_custom = XGate().control(1, ctrl_state=0, label='Label')
qc.append(cx_custom, [0, 1])

# Custom CCX-like gate with two controls and ctrl_state=1
# For two controls, ctrl_state can be given as an integer or bitstring.
ccx_custom = XGate().control(2, ctrl_state=1, label='Label')
qc.append(ccx_custom, [0, 1, 2])

print(qc)