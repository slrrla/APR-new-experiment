from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I, Measurement
from qiskit.utils import QuantumInstance

# Define the quantum circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Prepare the observable
obs = (Z ^ I) - 1j * (Y ^ I)

# Use the QuantumInstance to simulate the state
backend = Aer.get_backend('statevector_simulator')
quantum_instance = QuantumInstance(backend)

# Convert the circuit to a StateFn
state_fn = StateFn(state)

# Evaluate the expectation value
exp_val = ~StateFn(obs) @ state_fn

# Output the results
print('Eval ', exp_val.eval())  # Expect a complex number as output
print('Qasm ', CircuitSampler(quantum_instance).convert(exp_val).eval())  # Expect a value close to 0 (up to shot noise)