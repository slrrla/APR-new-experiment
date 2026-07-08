from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

# Create the quantum circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Define the observable
obs = (Z ^ I) - 1j * (Y ^ I)

# Create StateFn for the state
state_fn = StateFn(state)

# Calculate expectation value
exp_val = ~state_fn @ StateFn(obs)

# Print the expectation value
print('Eval ', exp_val.eval())  # Expect a complex number result
print('Qasm ', CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)).convert(exp_val).eval())  # Expect a real number result