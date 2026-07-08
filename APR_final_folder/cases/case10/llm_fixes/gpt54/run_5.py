from qiskit import QuantumCircuit
from qiskit.circuit.library import PhaseGate

qc = QuantumCircuit(1)
qc.append(PhaseGate(0.24), [0])
print(qc.decompose())
