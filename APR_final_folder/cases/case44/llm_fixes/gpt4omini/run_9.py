from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

# Define the quantum circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Define the observable
obs = (Z ^ I) - 1j * (Y ^ I)

# Create the state function from the quantum circuit
state_fn = StateFn(state)

# Create the expectation value expression
exp_val = state_fn.adjoint() @ StateFn(obs) @ state_fn

# Use a quantum simulator to evaluate the expectation value
backend = Aer.get_backend('qasm_simulator')
quantum_instance = QuantumInstance(backend, shots=100000)
sampler = CircuitSampler(quantum_instance)

# Evaluate the expectation value
print('Eval ', exp_val.eval())  # Expecting a complex number
print('Qasm ', sampler.convert(exp_val).eval())  # Expecting a value (up to shot noise)