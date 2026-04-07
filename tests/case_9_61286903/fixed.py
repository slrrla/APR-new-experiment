from qiskit import QuantumCircuit
from qiskit.circuit.library import MCXGate

# FIX: Use MCXGate for quantum-controlled operations
qc = QuantumCircuit(3)
qc.h(0)
# Multi-controlled X: qubits 0,1 control qubit 2, triggers on ctrl_state='10'
qc.append(MCXGate(2, ctrl_state='10'), [0, 1, 2])
print(qc)
