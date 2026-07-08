from qiskit import QuantumCircuit
import qiskit.quantum_info as qi
from qiskit.circuit.library import CXGate

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0,1)

# correct: construct Operator from the CNOT gate's matrix
op_cx = qi.Operator(CXGate().to_matrix())

# or get the operator of the full circuit
op_circ = qi.Operator(qc)

# op_cx and op_circ are valid qi.Operator objects
