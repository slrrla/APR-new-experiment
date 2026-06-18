from qiskit import Aer, QuantumCircuit, transpile
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance
from qiskit.quantum_info import Statevector

# Prepare the quantum circuit
state = QuantumCircuit(2)

state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)
# Add a measurement to the quantum circuit to project the state
state.measure_all()

# Transpile the circuit for the backend
transpiled_circuit = transpile(state, Aer.get_backend('qasm_simulator'))

# Define the observable
obs = (Z ^ I) - 1j * (Y ^ I)

# Use CircuitSampler to compute the expectation value
sampler = CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'), shots=100000))

# Compute the expectation value
exp_val = sampler.convert(StateFn(obs) @ StateFn(transpiled_circuit))

print('Eval ', exp_val.eval())
print('Qasm ', exp_val.eval())  # This gives the expected value on the simulated circuit