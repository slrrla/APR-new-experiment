from qiskit import QuantumCircuit
import qiskit.quantum_info as qi
from qiskit.circuit.library import CXGate

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

qc.draw('mpl')

# Valid: tensor-product label of supported 1-qubit operators
op_hi = qi.Operator.from_label('HI')

# Correct: build the CX operator from the gate object
op_cx = qi.Operator(CXGate())

# Also valid: build an operator from the full circuit
op_qc = qi.Operator(qc)
