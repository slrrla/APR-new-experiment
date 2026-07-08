from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I, PauliExpectation
from qiskit.utils import QuantumInstance

# Create the quantum circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Create the observable
obs = (Z ^ I) - 1j * (Y ^ I)

# Create StateFn for the circuit
state_fn = StateFn(state)

# Setup the expectation value computation
expectation = ~state_fn @ obs

# Use CircuitSampler to evaluate the expectation value
backend = Aer.get_backend('qasm_simulator')
quantum_instance = QuantumInstance(backend, shots=100000)
sampler = CircuitSampler(quantum_instance)

# Evaluate expectation value
exp_val = sampler.convert(expectation).eval()

# Output results
print(state)
print('Eval ', expectation.eval())  # = 0+1j (this can still be used)
print('Qasm ', exp_val)  # This will give the sampled expectation value