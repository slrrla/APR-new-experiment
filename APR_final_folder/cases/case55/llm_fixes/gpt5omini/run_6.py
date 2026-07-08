
from qiskit.opflow import EvolvedOp, X
from qiskit.opflow.evolutions import PauliTrotterEvolution

op = EvolvedOp(0.5 * X)

# Convert the abstract EvolvedOp into a CircuitOp using a chosen evolution method
evolution = PauliTrotterEvolution()
circuit_op = evolution.convert(op)

# Now you can get an Instruction
instr = circuit_op.to_instruction()
print(instr)
