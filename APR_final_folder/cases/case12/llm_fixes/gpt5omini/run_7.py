
from qiskit import QuantumCircuit, Aer, execute

# create circuit
qc = QuantumCircuit(2, 2)
qc.h([0, 1])
qc.measure_all()

# get backend and execute
backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend=backend, shots=1024)
res = job.result()
print(res.get_counts())
