
from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

circuit = QuantumCircuit(2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
circuit.measure_all()

backend = AerSimulator()
compiled = transpile(circuit, backend)
job = backend.run(compiled, shots=1024)
result = job.result()

counts = result.get_counts()
print(counts)
print(circuit)
