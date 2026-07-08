
from qiskit import *
import qiskit.quantum_info as qi

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0,1)

qc.draw('mpl')

# good: convert the circuit to an Operator (this yields the 4x4 matrix for H ⊗ CX)
op = qi.Operator(qc)    # <-- correct way to get the CNOT-containing operator
print(op.data)
