from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I, PauliExpectation
from qiskit.utils import QuantumInstance

# Create the quantum circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)
print(state)

# Define the observable
obs = (Z ^ I) - 1j * (Y ^ I)

# Create the StateFn for the circuit and the observable
state_fn = StateFn(state)
observable = StateFn(obs, is_measurement=True)

# Use PauliExpectation to compute the expectation value
expectation = PauliExpectation().convert(observable @ state_fn)

# Evaluate the expectation value
print('Eval ', expectation.eval())  # Should give a complex number
print('Qasm ', CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)).convert(expectation).eval())  # Should give the expectation value with shot noise