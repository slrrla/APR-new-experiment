from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

# Operator from a circuit
op = Operator(qc)

# Or directly from the gate object
from qiskit.circuit.library import CXGate
cx_op = Operator(CXGate())
