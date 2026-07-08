from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

# Create a quantum circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Convert the circuit to a StateFn
state_fn = StateFn(state)

# Define the observable
obs = (Z ^ I) - 1j * (Y ^ I)

# Calculate the expectation value
exp_val = ~StateFn(obs) @ state_fn

# Print the expectation value
print('Expectation Value:', exp_val.eval())

# Setup the sampler and evaluate using the qasm simulator
sampler = CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000))
qasm_exp_val = sampler.convert(exp_val).eval()

# Print the QASM evaluation result
print('Qasm Expectation Value:', qasm_exp_val)