
from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)

# CNOT with control active on '0' (control is qubit 0, target is qubit 1)
cx_ctrl0 = XGate().control(1, ctrl_state='0', label='Label')
qc.append(cx_ctrl0, [0, 1])

# Toffoli with both controls active on '1' (equivalent to standard ccx but created with explicit ctrl_state)
ccx_ctrl11 = XGate().control(2, ctrl_state='11', label='Label')
qc.append(ccx_ctrl11, [0, 1, 2])
