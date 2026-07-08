from qiskit.opflow import X
from qiskit.circuit.library import PauliEvolutionGate
from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.append(PauliEvolutionGate(X, time=0.5), [0])

inst = qc.to_instruction()
