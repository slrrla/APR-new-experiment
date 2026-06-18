from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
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

# opflow expectation
exp_val = ~StateFn(obs) @ StateFn(state)

# analytic eval (symbolic / exact)
print('Analytic:', exp_val.eval())  # complex value

# use statevector simulator so the complex expectation is recovered
sim = AerSimulator(method='statevector')      # or 'aer_simulator_statevector' depending on version
qi = QuantumInstance(sim)
sv_sampler = CircuitSampler(qi).convert(exp_val)
print('Statevector sampler:', sv_sampler.eval())  # matches analytic (complex) result
