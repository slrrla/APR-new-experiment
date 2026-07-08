
from qiskit import QuantumCircuit, transpile, assemble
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
qc.measure(0, 0)
qc.measure(1, 1)
qc.measure(2, 2)
qc.measure(3, 3)

# set up simulator and run
sim = AerSimulator()
tqc = transpile(qc, sim)
qobj = assemble(tqc, shots=1024)
result = sim.run(qobj).result()
counts = result.get_counts()
plot_histogram(counts)
