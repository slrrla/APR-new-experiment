from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)

# Controlled-X with one control, open control state |0>
cx_gate = XGate().control(1, ctrl_state='0', label='Label')
qc.append(cx_gate, [0, 1])

# Double-controlled-X with two controls.
# Example: ctrl_state='01' means:
# - qubit 0 must be |0>
# - qubit 1 must be |1>
ccx_gate = XGate().control(2, ctrl_state='01', label='Label')
qc.append(ccx_gate, [0, 1, 2])

print(qc)