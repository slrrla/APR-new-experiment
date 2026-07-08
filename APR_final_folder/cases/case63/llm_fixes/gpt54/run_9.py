from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")
qc = QuantumCircuit(qr, cr0, cr1)

# Prepare |1>
qc.x(qr[0])

# Measure into the register that will be used for the classical condition
qc.measure(qr[0], cr1[2])   # sets cr1 to decimal 4 when qubit is |1>

# Apply X conditioned on cr1 == 4
qc.x(qr[0]).c_if(cr1, 4)

# Final measurement
qc.measure(qr[0], cr0[0])

backend = Aer.get_backend("qasm_simulator")
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1024).result()
counts = result.get_counts()

print(counts)