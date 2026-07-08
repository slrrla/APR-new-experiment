from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import Aer
from qiskit.circuit.library import CDKMRippleCarryAdder

n = 8

# The CDKM adder uses registers: cin, a, b, cout
# Total qubits = 1 + n + n + 1 = 2*n + 2
qr = QuantumRegister(2 * n + 2)
qc = QuantumCircuit(qr)

# Prepare inputs:
# a = |1,0,0,...> on the first n-qubit input register
qc.x(qr[1])

# b = |1,0,0,...> on the second n-qubit input register
qc.x(qr[1 + n])

adder = CDKMRippleCarryAdder(n)

# Append the adder to the full set of qubits in the required order:
# cin, a[0:n], b[0:n], cout
qc.append(adder, qr[:])

backend = Aer.get_backend("statevector_simulator")
job = backend.run(qc)
result = job.result()
statevector = result.get_statevector(qc)

print(statevector)
