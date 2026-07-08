
from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
# CNOT active on |0> (invert control, apply CNOT, invert back)
qc.x(0)
qc.cx(0, 1)
qc.x(0)

# Standard Toffoli (controls active on |1| by default)
qc.ccx(0, 1, 2)
