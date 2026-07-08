
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

qr = QuantumRegister(2, name='qreg')
cr = ClassicalRegister(2, name='creg')
qc = QuantumCircuit(qr, cr)
qc.h(qr)
qc.measure_all()

sim = AerSimulator()
tqc = transpile(qc, sim)
res = sim.run(tqc, shots=1024).result()
print(res.get_counts())
