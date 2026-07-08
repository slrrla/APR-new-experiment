
from qiskit import QuantumCircuit, Aer, execute, transpile
from qiskit.visualization import plot_histogram

qc = QuantumCircuit(4, 4)
qc.cx(3, 1)
qc.cx(1, 0)
qc.cx(0, 1)
qc.ccx(3, 2, 1)
qc.cx(1, 2)
qc.cx(3, 2)
qc.measure(0, 0)
qc.measure(1, 1)
qc.measure(2, 2)
qc.measure(3, 3)

# Get Aer simulator backend (use 'aer_simulator' in modern Aer)
backend = Aer.get_backend('aer_simulator')

# transpile for the backend (recommended)
qc_t = transpile(qc, backend)
job = execute(qc_t, backend=backend, shots=1024)
result = job.result()
counts = result.get_counts()
plot_histogram(counts)
