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

# Use a statevector backend to obtain the complex expectation correctly
qi = QuantumInstance(Aer.get_backend('statevector_simulator'))
sampled = CircuitSampler(qi).convert(exp_val).eval()

print("Exact eval:", exp_val.eval())    # exact algebraic evaluation
print("Statevector sampled eval:", sampled)  # will match the exact complex value
