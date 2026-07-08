from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate
import qiskit.quantum_info as qi

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

qc.draw('mpl')

# Valid tensor-product label
op_hi = qi.Operator.from_label('HI')

# Correct way to build the CX operator
op_cx = qi.Operator(CXGate())

# alternatively:
# op_cx = qi.Operator.from_circuit(QuantumCircuit(2).cx(0, 1))  # not valid as written because cx returns an instruction handle
# proper circuit-based construction:
cx_circ = QuantumCircuit(2)
cx_circ.cx(0, 1)
op_cx_from_circ = qi.Operator(cx_circ)
