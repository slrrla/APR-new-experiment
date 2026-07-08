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

print(state)
print(exp_val)

# Exact evaluation
print("Eval:", exp_val.eval())   # expected: (1+0j)

# Sampled evaluation
qi = QuantumInstance(Aer.get_backend("qasm_simulator"), shots=100000)
sampled = CircuitSampler(qi).convert(exp_val).eval()
print("Qasm:", sampled)          # expected: close to (1+0j)
