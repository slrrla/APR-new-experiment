from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance
from qiskit.quantum_info import Statevector

# Create a quantum circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Get the state vector after the circuit execution
backend = Aer.get_backend('statevector_simulator')
result = backend.run(state).result()
statevector = result.get_statevector()

# Define the observable
obs = (Z ^ I) - 1j * (Y ^ I)

# Create StateFn from the resulting state vector
state_fn = StateFn(statevector)

# Evaluate the expectation value
exp_val = ~StateFn(obs) @ state_fn

print('Expectation Value:', exp_val.eval())
print('Qasm:', CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000)).convert(exp_val).eval())