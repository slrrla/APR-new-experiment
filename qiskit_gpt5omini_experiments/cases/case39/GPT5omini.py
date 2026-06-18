from qiskit import QuantumCircuit, transpile
from qiskit.visualization import plot_histogram

# import Aer in a way that works across Qiskit/Aer versions
try:
    # preferred when qiskit exposes Aer
    from qiskit import Aer
except Exception:
    # fallback when Aer is in the separate qiskit_aer package
    from qiskit_aer import Aer

# build circuit
qc = QuantumCircuit(4, 4)
qc.cx(3, 1)
qc.cx(1, 0)
qc.cx(0, 1)
qc.ccx(3, 2, 1)
qc.cx(1, 2)
qc.cx(3, 2)
qc.measure(range(4), range(4))  # equivalent to the four measure calls

# choose an Aer simulator backend (modern name is 'aer_simulator')
backend = Aer.get_backend('aer_simulator')

# transpile and run the job
tc = transpile(qc, backend)
job = backend.run(tc, shots=1024)
result = job.result()
counts = result.get_counts()
plot_histogram(counts)
