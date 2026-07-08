from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, SparsePauliOp

state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

psi = Statevector.from_instruction(state)

Z_I = SparsePauliOp.from_list([("ZI", 1.0)])
Y_I = SparsePauliOp.from_list([("YI", 1.0)])

exp_val = psi.expectation_value(Z_I) - 1j * psi.expectation_value(Y_I)

print("Expectation value:", exp_val)
