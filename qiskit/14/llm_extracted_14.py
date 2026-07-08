from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance

# Create the quantum circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Prepare the observable
obs = (Z ^ I) - 1j * (Y ^ I)

# Convert the circuit to a state vector
state_fn = StateFn(state, isCircuit=True)

# Calculate the expectation value
exp_val = ~state_fn @ StateFn(obs)

# Evaluate the expectation value and print results
print('Eval ', exp_val.eval())  
print('Qasm ', CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)).convert(exp_val).eval())
