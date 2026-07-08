from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Build circuit
qc = QuantumCircuit(2)
qc.save_statevector(label="initial")
qc.h(0)
qc.save_statevector(label="after_h")
qc.cx(0, 1)
qc.save_statevector(label="final")

# Run on Aer simulator
backend = AerSimulator()
result = backend.run(qc).result()

# Retrieve all saved statevectors
data = result.data(0)
sv_initial = data["initial"]
sv_after_h = data["after_h"]
sv_final = data["final"]

print("Initial statevector:", sv_initial)
print("After H on qubit 0:", sv_after_h)
print("Final statevector:", sv_final)