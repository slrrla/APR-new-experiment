
from qiskit import QuantumCircuit, transpile
from qiskit.visualization import plot_histogram
from qiskit.providers.aer import AerSimulator

# build circuit
qc = QuantumCircuit(4, 4)
qc.cx(3, 1)
qc.cx(1, 0)
qc.cx(0, 1)
qc.ccx(3, 2, 1)
qc.cx(1, 2)
qc.cx(3, 2)

# measure all qubits into corresponding classical bits
qc.measure(range(4), range(4))

# use AerSimulator explicitly
sim = AerSimulator()

# transpile to the simulator and run
tqc = transpile(qc, sim)
job = sim.run(tqc, shots=1024)
result = job.result()
counts = result.get_counts()
plot_histogram(counts)
