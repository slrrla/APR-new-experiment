adder.compose(p, [1,2,3,4,5,6,7,8], inplace=True, front=True)
adder.compose(q, [9,10,11,12,13,14,15,16], inplace=True, front=True)


from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import CDKMRippleCarryAdder
from qiskit_aer import Aer

# Build 8-qubit input states for the two addends
p = QuantumCircuit(8)
p.x(0)  # value 1

q = QuantumCircuit(8)
q.x(0)  # value 1

# Create the 8-bit ripple-carry adder
adder = CDKMRippleCarryAdder(8)

# Inspect/register-aware mapping:
# For CDKMRippleCarryAdder(8), the usual layout is:
# [cin] + a[0..7] + b[0..7] + [cout]
# so:
#   a register -> qubits 1..8
#   b register -> qubits 9..16
#
# To avoid mistakes, verify enough qubits exist first.
if adder.num_qubits < 17:
    raise ValueError(f"Unexpected adder size: {adder.num_qubits} qubits")

a_qubits = list(range(1, 9))
b_qubits = list(range(9, 17))

# Compose the prepared inputs onto the adder inputs
adder.compose(p, qubits=a_qubits, inplace=True, front=True)
adder.compose(q, qubits=b_qubits, inplace=True, front=True)

# Simulate
backend = Aer.get_backend("statevector_simulator")
t_adder = transpile(adder, backend)
job = backend.run(t_adder)
result = job.result()
statevector = result.get_statevector()

print("Adder qubits:", adder.num_qubits)
print("Statevector dimension:", len(statevector))


from qiskit import QuantumCircuit, ClassicalRegister, transpile
from qiskit.circuit.library import CDKMRippleCarryAdder
from qiskit_aer import Aer

p = QuantumCircuit(8)
p.x(0)

q = QuantumCircuit(8)
q.x(0)

adder = CDKMRippleCarryAdder(8)

if adder.num_qubits < 17:
    raise ValueError(f"Unexpected adder size: {adder.num_qubits} qubits")

a_qubits = list(range(1, 9))
b_qubits = list(range(9, 17))

adder.compose(p, qubits=a_qubits, inplace=True, front=True)
adder.compose(q, qubits=b_qubits, inplace=True, front=True)

# Measure all qubits
meas = QuantumCircuit(adder.num_qubits, adder.num_qubits)
meas.compose(adder, inplace=True)
meas.measure(range(adder.num_qubits), range(adder.num_qubits))

backend = Aer.get_backend("aer_simulator")
t_circ = transpile(meas, backend)
job = backend.run(t_circ, shots=1024)
result = job.result()
counts = result.get_counts()

print(counts)