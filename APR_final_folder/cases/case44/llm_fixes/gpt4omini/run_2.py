from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I, Expectation
from qiskit.utils import QuantumInstance

# Define the quantum circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Define the observable
obs = (Z ^ I) - 1j * (Y ^ I)

# Create a StateFn for the quantum state and the observable
state_fn = StateFn(state)
obs_fn = StateFn(obs)

# Calculate the expectation value
expectation = Expectation().convert(obs_fn @ state_fn)

# Initialize the quantum instance and sampler
quantum_instance = QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)
sampler = CircuitSampler(quantum_instance)

# Evaluate the expectation value
exp_val = sampler.convert(expectation).eval()

# Print the results
print('Eval ', exp_val)