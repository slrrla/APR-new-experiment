
from qiskit.opflow import EvolvedOp, X, PauliTrotterEvolution

op = EvolvedOp(0.5 * X)
evolution = PauliTrotterEvolution()          # choose an evolution method
instruction = evolution.convert(op).to_instruction()
