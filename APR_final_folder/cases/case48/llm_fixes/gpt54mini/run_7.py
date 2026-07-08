from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.providers.fake_provider import FakeAlmaden

# Fake backend for realistic coupling map / basis gates
backend = FakeAlmaden()

# Build a simple circuit
circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

# Transpile for the fake backend
tcirc = transpile(circ, backend=backend, optimization_level=1)

# Simulate with Aer
sim_backend = AerSimulator.from_backend(backend)
result = sim_backend.run(tcirc, shots=1024).result()

print(result.get_counts())