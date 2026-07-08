from qiskit.opflow import X

# create an evolved operator via the exp_i() factory, then get an instruction
evolved = (0.5 * X).exp_i()
instr = evolved.to_instruction()
print(instr)
