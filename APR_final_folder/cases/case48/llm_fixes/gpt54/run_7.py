from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Build the circuit
circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

# Use a circuit simulator instead of legacy pulse simulation APIs
backend = AerSimulator()

# Transpile for the backend
tcirc = transpile(circ, backend)

# Run
result = backend.run(tcirc, shots=1024).result()
counts = result.get_counts()

print("Counts:", counts)


from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime.fake_provider import FakeAlmadenV2

backend = FakeAlmadenV2()

circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

tcirc = transpile(circ, backend)
print(tcirc)