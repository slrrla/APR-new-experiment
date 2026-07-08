from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

# prepare state
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# non-Hermitian observable
obs = (Z ^ I) - 1j * (Y ^ I)

exp_val = ~StateFn(obs) @ StateFn(state)

print('Analytic eval:', exp_val.eval())  # exact statevector result (complex)

# Use statevector simulator so phases are preserved
qi = QuantumInstance(Aer.get_backend('statevector_simulator'))
sv_sampler = CircuitSampler(qi).convert(exp_val)
print('Statevector sampler eval:', sv_sampler.eval())
