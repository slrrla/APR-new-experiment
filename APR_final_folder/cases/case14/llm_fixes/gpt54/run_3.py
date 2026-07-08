from qiskit import QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance
from qiskit_aer import Aer

state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

obs = (Z ^ I) - 1j * (Y ^ I)
exp_val = ~StateFn(obs) @ StateFn(state)

print("Symbolic:", exp_val)
print("Exact:", exp_val.eval())

qi = QuantumInstance(Aer.get_backend("aer_simulator_statevector"))
print("Sampled/statevector:", CircuitSampler(qi).convert(exp_val).eval())
