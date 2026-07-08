from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer

n_qubits = 5
backend = Aer.get_backend("qasm_simulator")

qc_list = []
for i in range(n_qubits):
    qc = QuantumCircuit(n_qubits, n_qubits)
    qc.x(i)
    qc.measure(range(n_qubits), range(n_qubits))
    qc_list.append(qc)

transpiled_circuits = transpile(qc_list, backend=backend)
jobs = [backend.run(circuit) for circuit in transpiled_circuits]

for job in jobs:
    result = job.result()
    print(result.get_counts())