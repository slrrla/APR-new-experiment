from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import AerSimulator

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")
qc = QuantumCircuit(qr, cr0, cr1)

qc.x(qr[0])
qc.measure(qr[0], cr1[0])   # populate the classical register used in the condition
qc.x(qr[0]).c_if(cr1, 4)    # conditional on the integer value of cr1
qc.measure(qr[0], cr0[0])

backend = AerSimulator()
tqc = transpile(qc, backend)
result = backend.run(tqc).result()
counts = result.get_counts()

print(counts)
