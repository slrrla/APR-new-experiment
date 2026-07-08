qc.measure(qr, cr)
  

from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import Aer

qr = QuantumRegister(2, name='qreg')
cr = ClassicalRegister(2, name='creg')
qc = QuantumCircuit(qr, cr)

qc.h(qr)
qc.measure(qr, cr)

backend = Aer.get_backend('qasm_simulator')
result = backend.run(qc, shots=1024).result()

print(result.get_counts(qc))


  from qiskit_aer import Aer