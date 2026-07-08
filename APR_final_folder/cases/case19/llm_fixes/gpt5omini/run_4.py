
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator
from qiskit.circuit.library import CXGate, HGate

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)
qc.draw('mpl')

# valid: label-based only for single-qubit-character labels (e.g. 'HI' if supported)
op_hi = Operator.from_label('HI')

# correct ways to get the CX operator:
op_cx_from_gate = Operator(CXGate())
op_cx_from_circuit = Operator(qc)         # whole-circuit operator
# alternatively, qc.to_operator() (if available) returns an Operator for the circuit:
op_from_qc_method = qc.to_operator()
