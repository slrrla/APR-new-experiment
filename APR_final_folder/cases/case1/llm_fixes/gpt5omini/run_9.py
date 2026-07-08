from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
# implement CX active on |0> for qubit 0 by inverting the control
qc.x(0)
qc.cx(0, 1, label='Label')
qc.x(0)

# standard Toffoli (active on |11>) — no ctrl_state kw
qc.ccx(0, 1, 2, label='Label')
