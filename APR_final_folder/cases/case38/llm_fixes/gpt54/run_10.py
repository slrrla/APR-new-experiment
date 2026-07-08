from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Build circuit
qc = QuantumCircuit(2)
qc.save_statevector(label="init")
qc.h(0)
qc.save_statevector(label="after_h")
qc.cx(0, 1)
qc.save_statevector(label="after_cx")

# Statevector simulator
backend = AerSimulator(method="statevector")

# Run
job = backend.run(qc)
result = job.result()

# Retrieve saved statevectors
data = result.data(0)
sv_init = data["init"]
sv_after_h = data["after_h"]
sv_after_cx = data["after_cx"]

print("Initial statevector:")
print(sv_init)

print("\nAfter H on qubit 0:")
print(sv_after_h)

print("\nAfter CX(0, 1):")
print(sv_after_cx)


  from qiskit_aer import AerSimulator
  

  backend.run(circuit)