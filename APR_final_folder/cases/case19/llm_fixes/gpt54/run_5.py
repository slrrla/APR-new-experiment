from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate
import qiskit.quantum_info as qi

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

qc.draw('mpl')

# Valid use of from_label for supported labels
qi.Operator.from_label('HI')

# Correct way to construct the CX operator
cx_op = qi.Operator(CXGate())

# Alternatively, from a circuit:
cx_circ = QuantumCircuit(2)
cx_circ.cx(0, 1)
cx_op2 = qi.Operator(cx_circ)
