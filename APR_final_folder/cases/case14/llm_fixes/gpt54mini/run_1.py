from qiskit import Aer, QuantumCircuit
from qiskit.opflow import StateFn, Z, Y, I, CircuitSampler
from qiskit.utils import QuantumInstance

state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

psi = StateFn(state)

exp_z = (~StateFn(Z ^ I) @ psi)
exp_y = (~StateFn(Y ^ I) @ psi)

backend = Aer.get_backend("qasm_simulator")
qi = QuantumInstance(backend, shots=100000)
sampler = CircuitSampler(qi)

z_val = sampler.convert(exp_z).eval()
y_val = sampler.convert(exp_y).eval()

obs_val = z_val - 1j * y_val

print("Shot-based Z:", z_val)
print("Shot-based Y:", y_val)
print("Combined observable:", obs_val)
