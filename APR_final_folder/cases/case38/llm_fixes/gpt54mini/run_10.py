from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Build circuit
qc = QuantumCircuit(2)
qc.save_statevector(label="initial")
qc.h(0)
qc.save_statevector(label="after_h")
qc.cx(0, 1)
qc.save_statevector(label="after_cx")

# Run on Aer simulator
backend = AerSimulator(method="statevector")
qc_t = transpile(qc, backend)
result = backend.run(qc_t, shots=1024).result()

# Retrieve saved statevectors
data = result.data(0)
initial = data["initial"]
after_h = data["after_h"]
after_cx = data["after_cx"]

print("Initial:", initial)
print("After H:", after_h)
print("After CX:", after_cx)