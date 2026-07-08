from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

obs = (Z ^ I) - 1j * (Y ^ I)
exp_val = ~StateFn(obs) @ StateFn(state)

# Exact evaluation
print("Exact:", exp_val.eval())

# Shot-based evaluation: estimate Hermitian parts separately
qi = QuantumInstance(Aer.get_backend("qasm_simulator"), shots=100000)
sampler = CircuitSampler(qi)

exp_z = (~StateFn(Z ^ I) @ StateFn(state))
exp_y = (~StateFn(Y ^ I) @ StateFn(state))

z_val = sampler.convert(exp_z).eval()
y_val = sampler.convert(exp_y).eval()

sampled_val = z_val - 1j * y_val
print("Sampled reconstructed:", sampled_val)
