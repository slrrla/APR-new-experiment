from qiskit import QuantumCircuit, execute
from qiskit_aer import Aer

qc = QuantumCircuit(1)
qc.h(0)
qc.measure_all()

backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1024)
result = job.result()
print(result.get_counts())
