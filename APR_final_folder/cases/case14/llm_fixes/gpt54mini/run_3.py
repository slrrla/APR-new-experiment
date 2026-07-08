from qiskit import QuantumCircuit
from qiskit.opflow import StateFn, Z, Y, I

state = QuantumCircuit(2)

state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

obs = (Z ^ I) - 1j * (Y ^ I)

exp_val = ~StateFn(obs) @ StateFn(state)

print(exp_val)
print("Exact eval:", exp_val.eval())
