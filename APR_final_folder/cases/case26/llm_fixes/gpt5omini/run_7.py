
from qiskit import QuantumCircuit, transpile, Aer
from qiskit.providers.aer import AerSimulator

# build circuit
circuit = QuantumCircuit(2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
circuit.measure_all()

# choose simulator backend compatible with current API
backend = AerSimulator()

# transpile for the chosen backend and run
compiled = transpile(circuit, backend)
job = backend.run(compiled, shots=1024)
result = job.result()

# get counts and print
counts = result.get_counts()   # no need to pass circuit object
print(counts)
print(circuit)
