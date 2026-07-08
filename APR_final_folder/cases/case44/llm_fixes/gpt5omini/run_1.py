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

# Use a statevector backend so complex expectation is preserved
qi = QuantumInstance(Aer.get_backend('statevector_simulator'))
sv_result = CircuitSampler(qi).convert(exp_val).eval()

print('Analytic / statevector expectation:', exp_val.eval())
print('Sampled on statevector backend:', sv_result)
