
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

# CX with control active on |0>: flip control, apply CX, flip back
qc.x(0)
qc.cx(0, 1)
qc.x(0)

# Standard Toffoli (controls active on |1| by default)
qc.ccx(0, 1, 2)
