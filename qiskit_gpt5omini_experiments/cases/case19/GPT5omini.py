from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator
from qiskit.circuit.library import CXGate

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0,1)

qc.draw('mpl')

# Correct ways to obtain the CNOT operator:
op_cx = Operator(CXGate().to_matrix())   # operator for the CX gate
op_qc = Operator(qc)                     # operator for the full circuit
