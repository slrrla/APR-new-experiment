
from qiskit.opflow import EvolvedOp, X
from qiskit.opflow.evolutions import PauliTrotterEvolution

# build the abstract evolution
op = EvolvedOp(0.5 * X)

# convert the abstract evolution into a circuit representation (Trotter synthesis)
evo = PauliTrotterEvolution()
circuit_op = evo.convert(op)      # returns a CircuitOp

# now produce an Instruction from that circuit-backed operator
instruction = circuit_op.to_instruction()

# `instruction` is now a qiskit.circuit.Instruction you can attach to circuits
