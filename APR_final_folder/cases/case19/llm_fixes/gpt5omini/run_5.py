from qiskit import QuantumCircuit
import qiskit.quantum_info as qi
from qiskit.circuit.library import CXGate, HGate  # or from qiskit.extensions import ... on older versions

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

qc.draw('mpl')

# Pauli label (valid)
qi.Operator.from_label('XI')   # or 'IX', 'XZ', etc. for Pauli strings

# Correct ways to get the CNOT operator:
op_cx = qi.Operator(CXGate())    # construct Operator directly from the CX gate
op_circuit = qi.Operator(qc)     # construct Operator from the whole circuit
