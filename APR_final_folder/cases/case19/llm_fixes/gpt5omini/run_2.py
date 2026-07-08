
from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate       # prefer circuit.library imports
import qiskit.quantum_info as qi

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# Correct ways to get the unitary:
U_circuit = qi.Operator(qc)                # operator for the whole circuit
U_cx = qi.Operator(CXGate())               # operator for a single CX gate
# (alternatively) U_cx = qi.Operator.from_instruction(CXGate())
