
from qiskit.opflow import EvolvedOp, X
from qiskit.opflow.evolutions import PauliTrotterEvolution

op = EvolvedOp(0.5 * X)
evo = PauliTrotterEvolution()          # choose a synthesis strategy
circuit_op = evo.convert(op)           # convert EvolvedOp -> operable CircuitOp
instr = circuit_op.to_instruction()    # now safe to get an Instruction
