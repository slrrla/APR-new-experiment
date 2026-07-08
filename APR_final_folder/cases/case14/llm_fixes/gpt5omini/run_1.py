
from qiskit import Aer, QuantumCircuit
from qiskit.opflow import StateFn, Z, Y, I, CircuitSampler
from qiskit.utils import QuantumInstance

# prepare the state circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# observable (same as original)
obs = (Z ^ I) - 1j * (Y ^ I)

# build the statefn for the circuit
psi = StateFn(state)               # |psi>
# build expectation <psi| obs |psi>
expectation = (~psi @ StateFn(obs) @ psi)

# exact (statevector) evaluation
print("Exact:", expectation.eval())

# sample with qasm simulator (convert to measurable circuits first)
qi = QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)
sampler = CircuitSampler(qi).convert(expectation)
print("Qasm:", sampler.eval())
