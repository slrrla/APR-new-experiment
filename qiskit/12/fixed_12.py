from qiskit import *
from qiskit_aer import Aer #Saumya: add for compatibilty
qr = QuantumRegister(2, name='qreg')
cr = ClassicalRegister(2, name='creg')
qc = QuantumCircuit(qr,cr)
qc.h(qr)
qc.measure(qc.qubits, qc.clbits)

bkd = Aer.get_backend('qasm_simulator')
#res = execute(qc, backend = bkd).result()
res = bkd.run(qc).result() #Saumya: Added this for compatibility

print(res.get_counts())
