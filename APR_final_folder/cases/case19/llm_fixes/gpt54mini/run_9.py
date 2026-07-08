from qiskit import QuantumCircuit
from qiskit.circuit.library import HGate, CXGate
import qiskit.quantum_info as qi

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# Draw circuit
qc.draw('mpl')

# Valid: single-qubit label tensor product
op_hi = qi.Operator.from_label('HI')

# Correct way: build operator from the actual CX gate
op_cx = qi.Operator(CXGate())

# Or, if you want the operator for the whole circuit:
op_qc = qi.Operator(qc)

print(op_hi)
print(op_cx)
print(op_qc)