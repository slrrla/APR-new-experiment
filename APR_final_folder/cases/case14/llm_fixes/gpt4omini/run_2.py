from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I, PauliSumOp
from qiskit.utils import QuantumInstance

# Create a quantum circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)
print(state)

# Define the observable
obs = PauliSumOp.from_list([('Z', 1), ('Y', -1j)])

# Create StateFn for the state and observable
state_fn = StateFn(state)
obs_fn = StateFn(obs)

# Correctly calculate the expectation value
exp_val = obs_fn @ state_fn

print('Eval ', exp_val.eval())  # Expect to evaluate to correct value
print('Qasm ', CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'),
                               shots=100000)).convert(exp_val).eval())  # Expect to evaluate to 0 (up to shot noise)