from qiskit import QuantumCircuit, ClassicalRegister, QuantumRegister, transpile
from qiskit_aer import Aer

qr = QuantumRegister(3, "q")
cr = ClassicalRegister(3, "c")
qc = QuantumCircuit(qr, cr)

# State to teleport: |1> on qubit 0
qc.x(qr[0])

# Create Bell pair between qubits 1 and 2
qc.h(qr[1])
qc.cx(qr[1], qr[2])

# Bell-basis operations
qc.cx(qr[0], qr[1])
qc.h(qr[0])

# Measure sender qubits
qc.measure(qr[0], cr[0])
qc.measure(qr[1], cr[1])

# Classical feed-forward corrections
qc.x(qr[2]).c_if(cr[1], 1)
qc.z(qr[2]).c_if(cr[0], 1)

# Final measurement of teleported qubit
qc.measure(qr[2], cr[2])

backend = Aer.get_backend("aer_simulator")
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1, memory=True).result()

print(result.get_memory()[0])
print(qc.draw())
