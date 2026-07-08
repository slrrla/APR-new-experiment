from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Build circuit
qc = QuantumCircuit(2)
qc.save_statevector(label="initial")
qc.h(0)
qc.save_statevector(label="after_h")
qc.cx(0, 1)
qc.save_statevector(label="after_cx")

# Run on Aer simulator
backend = AerSimulator()
result = backend.run(qc, shots=1024).result()

# Access saved statevectors
data = result.data(0)
initial_sv = data["initial"]
after_h_sv = data["after_h"]
after_cx_sv = data["after_cx"]

print("Initial:", initial_sv)
print("After H:", after_h_sv)
print("After CX:", after_cx_sv)