
from qiskit.opflow import EvolvedOp, PauliSumOp

pauli_sum = PauliSumOp.from_list([("X", 0.5)])   # make a PauliSumOp with coefficient 0.5
op = EvolvedOp(pauli_sum)
instr = op.to_instruction()  # now succeeds
