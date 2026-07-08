from qiskit import QuantumCircuit
from qiskit.circuit.library import CDKMRippleCarryAdder
from qiskit_aer import Aer

# Number of bits in each addend
n = 8

# Prepare input registers a and b
a = QuantumCircuit(n)
a.x(0)  # a = 00000001

b = QuantumCircuit(n)
b.x(0)  # b = 00000001

# Create the ripple-carry adder
# Qubit layout for kind="full" (default) is:
# [cin] + a[0..n-1] + b[0..n-1] + [cout]
adder = CDKMRippleCarryAdder(n)

# Compose inputs into the correct qubit locations
adder.compose(a, qubits=list(range(1, 1 + n)), inplace=True, front=True)
adder.compose(b, qubits=list(range(1 + n, 1 + 2 * n)), inplace=True, front=True)

# Save statevector for Aer simulator
adder.save_statevector()

backend = Aer.get_backend("aer_simulator_statevector")
result = backend.run(adder).result()
statevector = result.get_statevector(adder)

print(adder)
print(statevector)


from qiskit import QuantumCircuit, ClassicalRegister
from qiskit.circuit.library import CDKMRippleCarryAdder
from qiskit_aer import Aer

n = 8

a = QuantumCircuit(n)
a.x(0)  # 1

b = QuantumCircuit(n)
b.x(0)  # 1

adder = CDKMRippleCarryAdder(n)
adder.compose(a, qubits=list(range(1, 1 + n)), inplace=True, front=True)
adder.compose(b, qubits=list(range(1 + n, 1 + 2 * n)), inplace=True, front=True)

# Measure all qubits
meas = QuantumCircuit(adder.num_qubits, adder.num_qubits)
meas.compose(adder, inplace=True)
meas.measure(range(adder.num_qubits), range(adder.num_qubits))

backend = Aer.get_backend("aer_simulator")
result = backend.run(meas, shots=1024).result()
counts = result.get_counts()

print(meas)
print(counts)