
from qiskit import QuantumCircuit, transpile
from qiskit.visualization import plot_histogram
from qiskit_aer import AerSimulator

# build circuit
qc = QuantumCircuit(4, 4)
qc.cx(3, 1)
qc.cx(1, 0)
qc.cx(0, 1)
qc.ccx(3, 2, 1)
qc.cx(1, 2)
qc.cx(3, 2)
qc.measure(range(4), range(4))      # measure all qubits into all bits

# set up simulator and run
backend = AerSimulator()
tqc = transpile(qc, backend)        # transpile for the backend
job = backend.run(tqc, shots=1024)
result = job.result()
counts = result.get_counts()
plot_histogram(counts)
