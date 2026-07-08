from qiskit.opflow import EvolvedOp, X

op = EvolvedOp(0.5 * X)
inst = op.to_circuit().to_instruction()
