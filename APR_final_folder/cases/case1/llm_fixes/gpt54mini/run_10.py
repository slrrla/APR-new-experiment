from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)

# Open-controlled X on qubits 0 -> 1 (control state 0 means control-on-|0>)
cx_open = XGate().control(1, ctrl_state=0)
cx_open.label = "Label"
qc.append(cx_open, [0, 1])

# Standard Toffoli on qubits 0,1 -> 2
ccx = XGate().control(2)
ccx.label = "Label"
qc.append(ccx, [0, 1, 2])


from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
qc.cx(0, 1)
qc.ccx(0, 1, 2)