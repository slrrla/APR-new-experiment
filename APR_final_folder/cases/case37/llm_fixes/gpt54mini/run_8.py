from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import AerSimulator

n_qubits = 5
qc_list = []

for i in range(n_qubits):
    qr = QuantumRegister(n_qubits, name="q")
    cr = ClassicalRegister(n_qubits, name="c")
    qc = QuantumCircuit(qr, cr)
    qc.x(qr[i])
    qc.measure(qr, cr)
    qc_list.append(qc)

backend = AerSimulator()

# Transpile all circuits for the chosen backend
tqc_list = transpile(qc_list, backend)

# Run as a batch
job = backend.run(tqc_list)
result = job.result()

for idx, qc in enumerate(tqc_list):
    print(f"Circuit {idx}: {result.get_counts(qc)}")