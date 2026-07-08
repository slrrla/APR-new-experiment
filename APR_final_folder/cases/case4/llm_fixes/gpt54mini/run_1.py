from qiskit import QuantumCircuit, QuantumRegister
from qiskit_aer import Aer
from qiskit.circuit.library import CDKMRippleCarryAdder

n = 8

# Registers for the CDKM adder:
# cin: carry-in, a: first addend, b: second addend, cout: carry-out
cin = QuantumRegister(1, 'cin')
a = QuantumRegister(n, 'a')
b = QuantumRegister(n, 'b')
cout = QuantumRegister(1, 'cout')

qc = QuantumCircuit(cin, a, b, cout)

# Initialize inputs:
# Set a = 1 and b = 1 on the least significant qubit
qc.x(a[0])
qc.x(b[0])

# Append the adder
adder = CDKMRippleCarryAdder(n)
qc.append(adder, cin[:] + a[:] + b[:] + cout[:])

backend = Aer.get_backend('statevector_simulator')
job = backend.run(qc)
result = job.result()
statevector = result.get_statevector(qc)

print(statevector)
