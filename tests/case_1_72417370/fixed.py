from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

qc = QuantumCircuit(1)
qc.z(0)
qc.x(0)
qc.h(0)
qc.sdg(0)
qc.t(0)
qc.measure_all()  # FIX: add measurement

backend = AerSimulator()
result = backend.run(qc, shots=1024).result()
counts = result.get_counts()
print(counts)
