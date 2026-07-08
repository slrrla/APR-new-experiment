from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")
qc = QuantumCircuit(qr, cr0, cr1)

# Prepare qubit in |1>
qc.x(qr[0])

# Set cr1 to decimal 4 (binary 0100) by measuring a prepared |1> into bit 2,
# or more simply, use cr1 only as a condition target if your workflow supports it.
# Since classical registers cannot be directly assigned in a circuit,
# a practical fix is to condition on a register that is actually measured.
#
# Here is a minimal logical fix: condition on cr0 after measuring first.

qc.measure(qr[0], cr0[0])          # cr0 becomes ...0001
qc.x(qr[0]).c_if(cr0, 1)           # condition now refers to a written register
qc.measure(qr[0], cr1[0])          # optional second measurement to observe post-conditional result

backend = Aer.get_backend("aer_simulator")
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1024).result()
counts = result.get_counts()
print(counts)


from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")
qc = QuantumCircuit(qr, cr0, cr1)

qc.x(qr[0])
qc.x(qr[0]).c_if(cr1, 4)   # never fires because cr1 is never set
qc.measure(qr[0], cr0[0])

backend = Aer.get_backend("aer_simulator")
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1024).result()
counts = result.get_counts()
print(counts)