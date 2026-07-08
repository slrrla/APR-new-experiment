from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import QasmSimulator

circuit = QuantumCircuit(2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
circuit.measure_all()

backend = QasmSimulator()
transpiled_circuit = transpile(circuit, backend)
job = backend.run(transpiled_circuit, shots=1024)
result = job.result()

counts = result.get_counts()
print(counts)
print(circuit)
