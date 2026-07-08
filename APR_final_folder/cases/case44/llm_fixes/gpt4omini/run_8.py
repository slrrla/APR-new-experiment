from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance
import numpy as np

# Create the quantum circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)
print(state)

# Define the observable
obs = (Z ^ I) - 1j * (Y ^ I)

# Create a Quantum Instance with a backend
backend = Aer.get_backend('qasm_simulator')
quantum_instance = QuantumInstance(backend, shots=100000)

# Use the CircuitSampler to evaluate the expectation value
sampler = CircuitSampler(quantum_instance)

# Evaluate the expectation value
exp_val = sampler.convert(StateFn(obs).compose(StateFn(state)))

print('Eval ', exp_val.eval())  # Expect a complex number as output