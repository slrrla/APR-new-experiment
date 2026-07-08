from qiskit import QuantumCircuit, transpile
from qiskit_aer import QasmSimulator

# Build circuit
circuit = QuantumCircuit(2)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 1)
circuit.measure_all()

# Backend
backend = QasmSimulator()

# Transpile and run
tcircuit = transpile(circuit, backend)
job = backend.run(tcircuit, shots=1024)
result = job.result()

# Since only one circuit was executed, get_counts() with no argument is safest
counts = result.get_counts()

print(counts)
print(circuit)