from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance
from qiskit.quantum_info import Statevector

# Define the quantum circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Get the state vector after the circuit operations
state_vector = Statevector.from_dict(state)

# Define the observable
obs = (Z ^ I) - 1j * (Y ^ I)

# Create a StateFn from the state vector
state_fn = StateFn(state_vector)

# Evaluate the expectation value
exp_val = ~state_fn @ StateFn(obs)

print('Eval ', exp_val.eval())  # Expected output should be a valid complex number
print('Qasm ', CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'),
                               shots=100000)).convert(exp_val).eval())  # = 0 (up to shot noise)