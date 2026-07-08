from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I, PauliSumOp
from qiskit.utils import QuantumInstance

# Creating the quantum circuit
state = QuantumCircuit(2)

state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)
print(state)

# Define the observable
obs = PauliSumOp.from_list([('ZI', 1), ('-iYI', 1)])  # Correct observable representation

# Create a StateFn from the circuit
state_fn = StateFn(state)

# Create a CircuitSampler
backend = Aer.get_backend('qasm_simulator')
quantum_instance = QuantumInstance(backend, shots=100000)
sampler = CircuitSampler(quantum_instance)

# Calculate the expectation value
exp_val = sampler.eval(~state_fn @ obs)

print('Eval ', exp_val)  # Expectation value