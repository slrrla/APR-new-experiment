
from qiskit import transpile
from qiskit.providers.aer import AerSimulator
from qiskit import QuantumCircuit

circuit = QuantumCircuit(2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
circuit.measure_all()

backend = AerSimulator()
transpiled = transpile(circuit, backend)
job_sim = backend.run(transpiled, shots=1024)
result_sim = job_sim.result()

counts = result_sim.get_counts()  # or result_sim.get_counts(circuit) if you prefer
print(counts)
print(circuit)
