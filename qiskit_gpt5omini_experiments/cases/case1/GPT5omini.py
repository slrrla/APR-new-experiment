from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
# implement control-on-0 by X sandwich around a normal CX (control-on-1)
qc.x(0)
qc.cx(0, 1)
qc.x(0)

# standard Toffoli (control state = 1 by default)
qc.ccx(0, 1, 2)
