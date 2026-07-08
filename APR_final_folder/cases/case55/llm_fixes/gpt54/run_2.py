from qiskit.quantum_info import SparsePauliOp
from qiskit.circuit.library import PauliEvolutionGate

op = SparsePauliOp.from_list([("X", 0.5)])
inst = PauliEvolutionGate(op, time=1.0)
