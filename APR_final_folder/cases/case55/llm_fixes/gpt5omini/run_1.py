from qiskit.opflow import X, EvolvedOp
from qiskit.opflow.evolutions import MatrixEvolution

op = EvolvedOp(0.5 * X)
converted = MatrixEvolution().convert(op)
instr = converted.to_instruction()

# instr is now a Qt gate/instruction you can append to a QuantumCircuit
