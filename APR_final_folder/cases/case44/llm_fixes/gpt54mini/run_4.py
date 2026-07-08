from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

state = QuantumCircuit(2)

state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Hermitian observable only
obs = (Z ^ I)

exp_val = ~StateFn(obs) @ StateFn(state)

sampler = CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000))
print("Qasm:", sampler.convert(exp_val).eval())
