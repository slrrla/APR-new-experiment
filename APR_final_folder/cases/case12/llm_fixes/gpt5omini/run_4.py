
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, transpile

# build circuit
qr = QuantumRegister(2, name='qreg')
cr = ClassicalRegister(2, name='creg')
qc = QuantumCircuit(qr, cr)
qc.h(qr)
qc.measure(qr, cr)

# get simulator backend and run
simulator = Aer.get_backend('aer_simulator')   # use 'qasm_simulator' only on older Aer versions
t_qc = transpile(qc, simulator)
job = simulator.run(t_qc)
result = job.result()
print(result.get_counts())
