from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

# build circuit
circuit = QuantumCircuit(2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
circuit.measure_all()

# choose backend and transpile
backend = AerSimulator()
tqc = transpile(circuit, backend)

# run and get results
job = backend.run(tqc, shots=1024)
result = job.result()

# get counts for the executed circuit (no argument or index 0)
counts = result.get_counts()   # or result.get_counts(0)
print(counts)
print(circuit)
