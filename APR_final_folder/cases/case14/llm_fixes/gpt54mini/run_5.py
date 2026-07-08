from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

qi = QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)
sampler = CircuitSampler(qi)

exp_z = sampler.convert(~StateFn(Z ^ I) @ StateFn(state)).eval()
exp_y = sampler.convert(~StateFn(Y ^ I) @ StateFn(state)).eval()

combined = exp_z - 1j * exp_y
print("Combined sampled value:", combined)
