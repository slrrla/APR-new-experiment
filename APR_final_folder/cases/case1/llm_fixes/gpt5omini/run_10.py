
from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)

# controlled-X with control active when control qubit is |0>
cx_ctrl0 = XGate().control(1, ctrl_state=0)
cx_ctrl0.label = "Label"
qc.append(cx_ctrl0, [0, 1])

# doubly-controlled X (Toffoli) with controls active when they are |1>
ccx_ctrl1 = XGate().control(2, ctrl_state=1)
ccx_ctrl1.label = "Label"
qc.append(ccx_ctrl1, [0, 1, 2])
