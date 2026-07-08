
from qiskit.opflow import EvolvedOp, X, PauliTrotterEvolution

op = EvolvedOp(0.5 * X)
evo = PauliTrotterEvolution()
instr = evo.convert(op).to_instruction()
