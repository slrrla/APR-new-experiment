
from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)

# CX with control state 0:
cx_ctrl0 = XGate().control(1, ctrl_state=0)   # create a 1-control X with ctrl_state=0
cx_ctrl0.label = 'Label'                      # set label on the gate object
qc.append(cx_ctrl0, [0, 1])

# CCX (Toffoli) with control state 1 (default):
toffoli = XGate().control(2, ctrl_state=1)    # 2-control X (Toffoli); ctrl_state=1 is default
toffoli.label = 'Label'
qc.append(toffoli, [0, 1, 2])
