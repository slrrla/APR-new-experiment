
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")
qc = QuantumCircuit(qr, cr0, cr1)

qc.x(qr[0])                 # prepare |1>
qc.measure(qr[0], cr1[0])   # store measurement in cr1 (same register used by c_if)
qc.x(qr[0]).c_if(cr1, 1)    # apply X if cr1 == 1 (compare to integer 1 for single-bit result)

backend = Aer.get_backend('qasm_simulator')
counts = execute(qc, backend).result().get_counts()
print(counts)
