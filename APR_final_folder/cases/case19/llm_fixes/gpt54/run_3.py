from qiskit import QuantumCircuit
import qiskit.quantum_info as qi
from qiskit.circuit.library import CXGate

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

qc.draw('mpl')

# valid: tensor product label
op_hi = qi.Operator.from_label('HI')

# correct ways to get the CX operator
op_cx_1 = qi.Operator(CXGate())

cx_circ = QuantumCircuit(2)
cx_circ.cx(0, 1)
op_cx_2 = qi.Operator(cx_circ)
