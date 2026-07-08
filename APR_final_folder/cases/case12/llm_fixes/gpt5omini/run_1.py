
from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

# create a 2-qubit circuit and measure to classical bits
qc = QuantumCircuit(2, 2)
qc.h([0, 1])
qc.measure_all()

# use AerSimulator and the run() API
sim = AerSimulator()
qc_t = transpile(qc, sim)
job = sim.run(qc_t, shots=1024)
result = job.result()
print(result.get_counts())
