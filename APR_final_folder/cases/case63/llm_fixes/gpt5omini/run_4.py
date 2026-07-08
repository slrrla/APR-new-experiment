
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

qr = QuantumRegister(1, "q")
cr = ClassicalRegister(1, "c")   # use a single classical bit (or size matching your needs)
qc = QuantumCircuit(qr, cr)

qc.x(qr[0])                # prepare |1>
qc.measure(qr[0], cr[0])   # measure into the register we will condition on
qc.x(qr[0]).c_if(cr, 1)    # apply X only if measured value == 1

backend = Aer.get_backend('qasm_simulator')
result = execute(qc, backend, shots=1024).result()
print(result.get_counts())
