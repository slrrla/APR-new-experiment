from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

q1 = QuantumCircuit(2)

q1.save_statevector(label="initial")
q1.h(0)
q1.save_statevector(label="after_h")
q1.cx(0, 1)
q1.save_statevector(label="after_cx")

backend = AerSimulator()
result = backend.run(q1, shots=1024).result()

# Retrieve all saved statevectors
statevectors = result.data(0)

print(statevectors["initial"])
print(statevectors["after_h"])
print(statevectors["after_cx"])
