from qiskit import QuantumCircuit
from qiskit.quantum_info import SparsePauliOp, Statevector

state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Hermitian pieces
obs_z = SparsePauliOp.from_list([("ZI", 1.0)])
obs_y = SparsePauliOp.from_list([("YI", 1.0)])

sv = Statevector.from_instruction(state)
exp_z = sv.expectation_value(obs_z)
exp_y = sv.expectation_value(obs_y)

exp_val = exp_z - 1j * exp_y

print("Expectation value:", exp_val)
