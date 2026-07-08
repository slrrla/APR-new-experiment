from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile

# Use Aer import compatible with modern Qiskit setups
try:
    from qiskit_aer import Aer
except ImportError:
    from qiskit import Aer

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")
qc = QuantumCircuit(qr, cr0, cr1)

# Prepare |1>
qc.x(qr[0])

# Measure first so cr1 has a defined runtime value
qc.measure(qr[0], cr1[2])   # sets cr1 to 4 (binary 0100) when qubit is 1

# Apply X only if cr1 == 4
qc.x(qr[0]).c_if(cr1, 4)

# Final measurement
qc.measure(qr[0], cr0[0])

backend = Aer.get_backend("qasm_simulator")
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1024).result()
counts = result.get_counts()

print(counts)