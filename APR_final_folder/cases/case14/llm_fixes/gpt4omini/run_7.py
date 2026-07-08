from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

# Prepare the quantum circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Create the observable
obs = (Z ^ I) - 1j * (Y ^ I)

# Create a StateFn for the circuit
state_fn = StateFn(state)

# Compute the expectation value
exp_val = ~state_fn @ StateFn(obs)

# Output results
print('Expectation Value:', exp_val.eval())

# Use CircuitSampler to evaluate the expectation value
sampler = CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000))
print('Qasm Evaluation:', sampler.convert(exp_val).eval())