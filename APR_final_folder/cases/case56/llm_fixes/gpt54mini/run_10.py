from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.opflow import X, Z
from qiskit.opflow.evolutions import PauliTrotterEvolution
from qiskit.opflow import CircuitStateFn

time = 11.0
t = Parameter("t")

# Define the Hamiltonian as an opflow operator
H = (X ^ X ^ X) + (Z ^ Z ^ Z)

# Use the evolution primitive instead of Suzuki.convert directly
evo = PauliTrotterEvolution(reps=1)

# Numeric time
U1 = evo.convert((-1j * time) * H).to_circuit()
print(U1)

# Parameterized time
U2 = evo.convert((-1j * t) * H).to_circuit()
U2_t = U2.bind_parameters({t: time})
print(U2_t)