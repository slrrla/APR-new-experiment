from qiskit import QuantumCircuit, transpile
from qiskit_aer import QasmSimulator

circuit = QuantumCircuit(2, 2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
circuit.measure([0, 1], [0, 1])

backend = QasmSimulator()
transpiled_circuit = transpile(circuit, backend)
job_sim = backend.run(transpiled_circuit, shots=1024)
result_sim = job_sim.result()

counts = result_sim.get_counts()
print(counts)
print(circuit)
