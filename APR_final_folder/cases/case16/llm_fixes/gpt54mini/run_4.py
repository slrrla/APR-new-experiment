from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit import Aer

qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])
ghz.measure(qr, cr)

sim_backend = Aer.get_backend('qasm_simulator')
tqc = transpile(ghz, sim_backend)
sim_result = sim_backend.run(tqc, shots=1024).result()
print(sim_result.get_counts())
