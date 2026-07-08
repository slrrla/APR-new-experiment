from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I, PauliSumOp
from qiskit.utils import QuantumInstance

# Create a quantum circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Define the observable
obs = PauliSumOp.from_list([('Z', 1), ('I', -1j), ('Y', -1j)])

# Prepare the StateFn from the circuit (as a state vector)
state_fn = StateFn(state)

# Compute the expectation value
exp_val = ~state_fn @ StateFn(obs)

# Output the expectation value
print('Expectation Value:', exp_val.eval())

# Use CircuitSampler to get the expectation value from the quantum instance
backend = Aer.get_backend('qasm_simulator')
quantum_instance = QuantumInstance(backend, shots=100000)
sampler = CircuitSampler(quantum_instance)

# Get the expectation value using the sampler
exp_val_sampler = sampler.convert(exp_val).eval()
print('Qasm Expectation Value:', exp_val_sampler)