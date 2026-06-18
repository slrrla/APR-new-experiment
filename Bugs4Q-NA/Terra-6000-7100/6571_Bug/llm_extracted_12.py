from qiskit import *
from qiskit.providers.aer import Aer

qr = QuantumRegister(2, name='qreg')
cr = ClassicalRegister(2, name='creg')
qc = QuantumCircuit(qr, cr)

qc.h(qr)  # Apply Hadamard gate to both qubits
qc.measure(qr, cr)  # Measure each qubit into the classical register

bkd = Aer.get_backend('qasm_simulator')
res = execute(qc, backend=bkd).result()
print(res.get_counts())