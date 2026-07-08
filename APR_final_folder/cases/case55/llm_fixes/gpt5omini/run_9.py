
from qiskit.opflow import X

# create an evolution operator and convert to an Instruction
op = (0.5 * X).exp_i()
instr = op.to_instruction()
