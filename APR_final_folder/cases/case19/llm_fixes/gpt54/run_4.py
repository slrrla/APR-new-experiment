from qiskit import QuantumCircuit
import qiskit.quantum_info as qi

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

qc.draw('mpl')

# valid tensor-product label
op_hi = qi.Operator.from_label('HI')

# correct way to build a CX operator
cx_circ = QuantumCircuit(2)
cx_circ.cx(0, 1)
op_cx = qi.Operator(cx_circ)

# alternatively:
# from qiskit.circuit.library import CXGate
# op_cx = qi.Operator(CXGate())
