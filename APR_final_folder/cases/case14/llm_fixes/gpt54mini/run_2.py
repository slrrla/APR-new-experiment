from qiskit import Aer, QuantumCircuit
from qiskit.opflow import StateFn, Z, Y, I, PauliExpectation
from qiskit.utils import QuantumInstance

state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

obs = (Z ^ I) - 1j * (Y ^ I)
exp_val = ~StateFn(obs) @ StateFn(state)

# Exact
print("Eval:", exp_val.eval())

# If you want sampled evaluation, use a Hermitian observable instead
qi = QuantumInstance(Aer.get_backend("qasm_simulator"), shots=100000)
meas = PauliExpectation().convert(exp_val)
print("Sampled:", meas.eval(qi))
