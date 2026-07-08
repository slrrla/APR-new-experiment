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

# Create a StateFn from the circuit
state_fn = StateFn(state)

# Compute the expectation value
exp_val = state_fn.adjoint() @ obs @ state_fn

# Print the results
print('Eval:', exp_val.eval())  # Should return a complex number
print('Qasm:', CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'),
                               shots=100000)).convert(exp_val).eval())  # Should return an estimate based on shots