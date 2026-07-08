
from qiskit import QuantumCircuit, transpile, Aer
from qiskit.providers.aer import AerSimulator

# build circuit
circuit = QuantumCircuit(2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
circuit.measure_all()

# create simulator backend
backend = AerSimulator()

# transpile for the backend and run
compiled = transpile(circuit, backend)
job = backend.run(compiled, shots=1024)
result = job.result()

# get counts (no need to pass the original circuit object)
counts = result.get_counts()
print(counts)
print(circuit)
