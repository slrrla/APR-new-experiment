
from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

obs = (Z ^ I) - 1j * (Y ^ I)
exp_val = ~StateFn(obs) @ StateFn(state)

# Evaluate exactly via statevector
print('Exact:', exp_val.eval())

# Use a statevector backend for sampling/evaluation
qi = QuantumInstance(Aer.get_backend('statevector_simulator'))
sampled = CircuitSampler(qi).convert(exp_val)
print('Statevector backend sampled:', sampled.eval())
