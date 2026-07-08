from qiskit import Aer, QuantumCircuit
from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance
from qiskit.quantum_info import Statevector

# Step 1: Create the quantum circuit
state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

# Step 2: Convert the circuit to a state vector
statevector = Statevector.from_dict(state)

# Step 3: Define the observable
obs = (Z ^ I) - 1j * (Y ^ I)

# Step 4: Create the StateFn for the statevector
state_fn = StateFn(statevector)

# Step 5: Evaluate the expectation value
exp_val = StateFn(obs).adjoint().compose(state_fn)

# Printing results
print('Expectation Value: ', exp_val.eval())  # = 0+1j
print('Qasm Result: ', CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'),
                               shots=100000)).convert(exp_val).eval())  # = 0 (up to shot noise)