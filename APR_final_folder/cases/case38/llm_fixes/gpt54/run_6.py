from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Build circuit
qc = QuantumCircuit(2)
qc.save_statevector(label="initial")
qc.h(0)
qc.save_statevector(label="after_h")
qc.cx(0, 1)
qc.save_statevector(label="final")

# Use Aer simulator
backend = AerSimulator()
tqc = transpile(qc, backend)

# Run
result = backend.run(tqc).result()

# Retrieve saved statevectors from snapshot data
data = result.data(0)
sv_initial = data["initial"]
sv_after_h = data["after_h"]
sv_final = data["final"]

print("Initial:", sv_initial)
print("After H:", sv_after_h)
print("Final:", sv_final)