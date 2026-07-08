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
compiled_circuit = transpile(circuit, backend)
job = backend.run(compiled_circuit, shots=1024)
result = job.result()

# Retrieve counts from the result
counts = result.get_counts()
print(counts)
print(circuit)