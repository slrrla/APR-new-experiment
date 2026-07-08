
from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

# prepare state
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)
print(state)

# observable (complex)
obs = (Z ^ I) - 1j * (Y ^ I)

exp_val = ~StateFn(obs) @ StateFn(state)
print(exp_val)

# exact algebraic evaluation (symbolic/matrix)
print('Eval ', exp_val.eval())  # should show complex value

# Use a statevector backend so phases are preserved
qi = QuantumInstance(Aer.get_backend('statevector_simulator'))
sv_result = CircuitSampler(qi).convert(exp_val).eval()
print('Statevector sampled eval:', sv_result)  # matches the algebraic Eval above
