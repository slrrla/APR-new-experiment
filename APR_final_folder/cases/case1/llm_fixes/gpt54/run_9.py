qc.cx(0, 1, label='Label', ctrl_state=0)
qc.ccx(0, 1, 2, label='Label', ctrl_state=1)


from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate, CCXGate

qc = QuantumCircuit(3)

# Customized CX with open control (ctrl_state=0) and label
cx_gate = CXGate(ctrl_state=0)
cx_gate.label = "Label"
qc.append(cx_gate, [0, 1])

# Customized CCX with ctrl_state=1 and label
# For a 2-control gate, ctrl_state should be interpreted as a bitstring/integer
# over both control qubits. If you intend only the first control pattern,
# use the appropriate 2-bit value explicitly.
ccx_gate = CCXGate(ctrl_state='01')
ccx_gate.label = "Label"
qc.append(ccx_gate, [0, 1, 2])

print(qc)