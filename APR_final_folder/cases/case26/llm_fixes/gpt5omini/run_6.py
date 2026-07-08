
from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

# build circuit
circuit = QuantumCircuit(2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
circuit.measure_all()

# create backend (AerSimulator is the supported simulator)
backend = AerSimulator()

# transpile for the backend and run
tqc = transpile(circuit, backend)
job = backend.run(tqc, shots=1024)
result = job.result()

# get counts (no argument needed for a single circuit)
counts = result.get_counts()   # or result.get_counts(tqc) or result.get_counts(0)
print(counts)
print(circuit)
