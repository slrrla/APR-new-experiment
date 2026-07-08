from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Build circuit
qc = QuantumCircuit(2)
qc.save_statevector(label="sv0")   # Initial state
qc.h(0)
qc.save_statevector(label="sv1")   # After H
qc.cx(0, 1)
qc.save_statevector(label="sv2")   # After CX

# Simulate
backend = AerSimulator(method="statevector")
tqc = transpile(qc, backend)
result = backend.run(tqc).result()

# Retrieve saved snapshots
data = result.data(0)
sv0 = data["sv0"]
sv1 = data["sv1"]
sv2 = data["sv2"]

print("Initial:", sv0)
print("After H:", sv1)
print("After CX:", sv2)