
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

# Use a statevector backend to get the complex expectation exactly
backend = Aer.get_backend('statevector_simulator')
qi = QuantumInstance(backend)
sampler = CircuitSampler(qi).convert(exp_val)

print(exp_val)              # symbolic opflow expression
print('Exact eval:', exp_val.eval())       # should print 0+1j
print('Statevector sample:', sampler.eval())  # should match 0+1j
