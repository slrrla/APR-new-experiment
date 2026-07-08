from qiskit import QuantumCircuit
from qiskit.circuit.library import RXGate

qc = QuantumCircuit(1)
qc.append(RXGate(1.0), [0])
inst = qc.to_instruction()
