from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

n_qubits = 5
qc_list = []

for i in range(n_qubits):
    qc = QuantumCircuit(n_qubits, n_qubits)
    qc.x(i)
    qc.measure(range(n_qubits), range(n_qubits))
    qc_list.append(qc)

backend = AerSimulator()
transpiled_circuits = transpile(qc_list, backend=backend)
job = backend.run(transpiled_circuits)
result = job.result()

for i in range(n_qubits):
    print(result.get_counts(i))