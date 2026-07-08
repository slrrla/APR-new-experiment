from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

# Create the quantum circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Print the circuit
print(state)

# Define the observable
obs = (Z ^ I) - 1j * (Y ^ I)

# Create a StateFn from the quantum circuit
state_fn = StateFn(state)

# Use the CircuitSampler to evaluate the expectation value
backend = Aer.get_backend('qasm_simulator')
quantum_instance = QuantumInstance(backend, shots=100000)
sampler = CircuitSampler(quantum_instance)

# Correctly compute the expectation value
exp_val = sampler.convert(state_fn @ ~StateFn(obs))

# Print the results
print('Eval ', exp_val.eval())  # Expectation value
print('Qasm ', exp_val.eval())  # Expectation value from the sampler