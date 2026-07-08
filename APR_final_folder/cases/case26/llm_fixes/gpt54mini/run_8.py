from qiskit import QuantumCircuit, transpile
from qiskit_aer import QasmSimulator

# Create Bell state circuit
circuit = QuantumCircuit(2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
circuit.measure_all()

backend = QasmSimulator()

# Transpile for the backend and run
transpiled_circuit = transpile(circuit, backend)
job_sim = backend.run(transpiled_circuit, shots=1024)
result_sim = job_sim.result()

# Get counts from the single experiment
counts = result_sim.get_counts()

print(counts)
print(circuit)