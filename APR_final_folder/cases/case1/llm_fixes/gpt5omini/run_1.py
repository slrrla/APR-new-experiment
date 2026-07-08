
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

# control-on-0 for qubit 0: flip, apply CNOT, flip back
qc.x(0)
qc.cx(0, 1)
qc.x(0)

# Toffoli (controls active on |1| by default)
qc.ccx(0, 1, 2)
