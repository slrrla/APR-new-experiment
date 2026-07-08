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

# Use statevector simulator so complex expectations are preserved
qi = QuantumInstance(Aer.get_backend('statevector_simulator'))
sampler = CircuitSampler(qi).convert(exp_val)

print('Exact (operator) eval:', exp_val.eval())        # complex, e.g. 0+1j
print('Statevector sampled eval:', sampler.eval())     # matches exact complex value
