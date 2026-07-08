from qiskit import QuantumCircuit
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.quantum_info import SparsePauliOp

op = SparsePauliOp.from_list([("X", 0.5)])

qc = QuantumCircuit(1)
qc.append(PauliEvolutionGate(op, time=1.0), [0])

inst = qc.to_instruction()
