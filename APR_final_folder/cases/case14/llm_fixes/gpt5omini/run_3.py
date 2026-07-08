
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

# analytic opflow expectation (uses amplitudes)
exp_val = ~StateFn(obs) @ StateFn(state)
print('Analytic (opflow) =', exp_val.eval())  # 0+1j

# Use a statevector backend so the complex expectation is preserved
qi = QuantumInstance(Aer.get_backend('statevector_simulator'))
sampled = CircuitSampler(qi).convert(exp_val).eval()
print('Statevector-sampled =', sampled)  # should match analytic (0+1j)
