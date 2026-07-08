from qiskit import QuantumCircuit, transpile
from qiskit_aer import QasmSimulator

# Build circuit
circuit = QuantumCircuit(2, 2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
circuit.measure([0, 1], [0, 1])

# Backend
backend = QasmSimulator()

# Transpile and run
compiled_circuit = transpile(circuit, backend)
job = backend.run(compiled_circuit, shots=1024)
result = job.result()

# Safer: only one circuit was run
counts = result.get_counts()

print(counts)
print(circuit)


    counts = result.get_counts(compiled_circuit)