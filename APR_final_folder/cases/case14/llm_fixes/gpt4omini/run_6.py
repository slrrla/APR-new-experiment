from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance
from qiskit.quantum_info import Statevector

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

# Prepare the quantum instance
backend = Aer.get_backend('qasm_simulator')
quantum_instance = QuantumInstance(backend, shots=100000)

# Convert the state to a StateFn
state_fn = StateFn(state)

# Compute the expectation value
exp_val = ~StateFn(obs) @ state_fn

# Use CircuitSampler to evaluate the expectation value
sampler = CircuitSampler(quantum_instance)
expectation_value = sampler.convert(exp_val).eval()

# Print results
print('Eval ', exp_val.eval())  # This should be correctly computed now
print('Qasm ', expectation_value)  # Expectation value from the qasm simulator