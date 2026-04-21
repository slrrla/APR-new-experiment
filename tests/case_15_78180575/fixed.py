from qiskit_aer import Aer
from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.x(0)
qc.measure_all()

backend = Aer.get_backend('qasm_simulator')
result = backend.run(qc, shots=1024).result()
print(result.get_counts())
