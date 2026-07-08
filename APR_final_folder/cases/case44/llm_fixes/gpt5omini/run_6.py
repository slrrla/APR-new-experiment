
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

# analytic exact evaluation (StateFn.eval)
print('Analytic:', exp_val.eval())   # shows complex result

# Use a statevector backend so the imaginary part is preserved
qi = QuantumInstance(Aer.get_backend('statevector_simulator'))
sampled = CircuitSampler(qi).convert(exp_val)
print('Statevector sampled:', sampled.eval())   # matches analytic complex value
