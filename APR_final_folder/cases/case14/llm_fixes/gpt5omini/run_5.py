
from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

# prepare the 2-qubit state
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

obs = (Z ^ I) - 1j * (Y ^ I)
exp_val = ~StateFn(obs) @ StateFn(state)

# Use a statevector backend so phases are preserved
qi = QuantumInstance(Aer.get_backend('statevector_simulator'))
sampler = CircuitSampler(qi).convert(exp_val)

print("Analytic / opflow eval:", exp_val.eval())   # -> 0+1j
print("CircuitSampler (statevector):", sampler.eval())   # -> 0+1j
