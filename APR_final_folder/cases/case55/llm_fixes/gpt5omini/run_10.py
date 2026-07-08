
from qiskit.opflow import EvolvedOp, X, PauliTrotterEvolution

op = EvolvedOp(0.5 * X)
evo = PauliTrotterEvolution()
converted = evo.convert(op)         # convert the EvolvedOp to a concrete op/circuit
inst = converted.to_instruction()   # now safe to obtain an Instruction
print(inst)
