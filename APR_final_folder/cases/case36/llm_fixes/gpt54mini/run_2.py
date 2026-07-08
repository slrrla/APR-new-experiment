from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer

qc = QuantumCircuit(1)
qc.x(0)
qc.delay(1e-6, 0, unit='s')
qc.rx(3.1416, 0)

backend = Aer.get_backend('statevector_simulator')
tqc = transpile(qc, backend)
result = backend.run(tqc).result()
outputstate = result.get_statevector(tqc)
print(outputstate)
