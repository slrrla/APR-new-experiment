from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

# Create the quantum circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Define the observable
obs = (Z ^ I) - 1j * (Y ^ I)

# Create StateFn for the circuit state
state_fn = StateFn(state)

# Create a CircuitSampler instance
backend = QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)
sampler = CircuitSampler(backend)

# Calculate the expectation value
exp_val = sampler.convert(~state_fn @ StateFn(obs))

# Print results
print('Eval ', exp_val.eval())  # = 0+1j
print('Qasm ', exp_val.eval())  # = 0 (up to shot noise)