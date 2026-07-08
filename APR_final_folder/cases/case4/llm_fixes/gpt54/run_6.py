from qiskit import QuantumCircuit
from qiskit.circuit.library import CDKMRippleCarryAdder
from qiskit_aer import Aer

# Number of bits in each addend
n = 8

# Create the ripple-carry adder
adder = CDKMRippleCarryAdder(n)

# Inspect/register layout:
# For CDKMRippleCarryAdder, the qubits are typically arranged as:
# [cin] + a-register(n) + b-register(n) + [cout]
#
# We want to prepare:
# a = 1  -> set a[0]
# b = 1  -> set b[0]

# Get the circuit qubits
qubits = adder.qubits

# Map according to standard CDKM full-adder layout:
cin = qubits[0]
a = qubits[1:1 + n]
b = qubits[1 + n:1 + 2 * n]
cout = qubits[-1]

# Prepare inputs a=1 and b=1
adder.x(a[0])
adder.x(b[0])

# Simulate
backend = Aer.get_backend("statevector_simulator")
job = backend.run(adder)
result = job.result()
statevector = result.get_statevector()

print(adder.draw())
print(statevector)