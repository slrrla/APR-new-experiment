
from qiskit import QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.providers.aer import AerSimulator
from qiskit.utils import QuantumInstance

# prepare state
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# non-Hermitian observable
obs = (Z ^ I) - 1j * (Y ^ I)

# symbolic expectation
exp_val = ~StateFn(obs) @ StateFn(state)
print('Exact (statevector) eval:', exp_val.eval())  # complex result, e.g. 0+1j

# Use a statevector simulator for sampling / CircuitSampler
qi = QuantumInstance(AerSimulator(method='statevector'))
sampled = CircuitSampler(qi).convert(exp_val).eval()
print('CircuitSampler with statevector:', sampled)  # matches the complex result
