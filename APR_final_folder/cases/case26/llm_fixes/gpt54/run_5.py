from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

circuit = QuantumCircuit(2, 2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
circuit.measure([0, 1], [0, 1])

backend = AerSimulator()
tcircuit = transpile(circuit, backend)

job = backend.run(tcircuit, shots=1024)
result = job.result()

counts = result.get_counts(tcircuit)
print(counts)
print(circuit)
