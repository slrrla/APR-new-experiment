from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance
from qiskit.circuit import Measure

# Create the quantum circuit
state = QuantumCircuit(2)

# Apply gates
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Add measurement to the circuit
state.measure_all()

# Prepare the observable
obs = (Z ^ I) - 1j * (Y ^ I)

# Create a StateFn for the circuit
state_fn = StateFn(state)

# Calculate the expectation value
exp_val = ~state_fn @ StateFn(obs)

# Set up the quantum instance and sampler
backend = Aer.get_backend('qasm_simulator')
quantum_instance = QuantumInstance(backend, shots=100000)
sampler = CircuitSampler(quantum_instance)

# Evaluate the expectation value
print('Eval ', exp_val.eval())  # Should give the expected value directly
print('Qasm ', sampler.convert(exp_val).eval())  # Should give the sampled expectation value