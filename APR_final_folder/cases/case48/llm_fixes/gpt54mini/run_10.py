from qiskit import QuantumCircuit, transpile
from qiskit.providers.fake_provider import FakeAlmaden
from qiskit_aer import AerSimulator

# Mock backend for coupling map / basis gates
backend = FakeAlmaden()

# Build circuit
circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

# Transpile for the backend
tcirc = transpile(circ, backend=backend, optimization_level=1)

# Run on Aer simulator
sim = AerSimulator.from_backend(backend)
result = sim.run(tcirc, shots=1).result()

print(result.get_counts())