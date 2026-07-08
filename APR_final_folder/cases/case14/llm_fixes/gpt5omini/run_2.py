
from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

# prepare circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# observable (Z ⊗ I) - i (Y ⊗ I)
obs = (Z ^ I) - 1j * (Y ^ I)

# expectation value operator
exp_val = ~StateFn(obs) @ StateFn(state)

print("Analytic (eval on opflow):", exp_val.eval())  # exact from opflow

# Use a statevector simulator so CircuitSampler produces the correct expectation
qi = QuantumInstance(Aer.get_backend('statevector_simulator'))
sampled = CircuitSampler(qi).convert(exp_val).eval()
print("Sampled (statevector simulator):", sampled)
