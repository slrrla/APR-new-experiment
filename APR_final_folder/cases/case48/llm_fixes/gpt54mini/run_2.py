from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.providers.fake_provider import FakeAlmaden

backend = FakeAlmaden()

circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

sim = AerSimulator.from_backend(backend)
tcirc = transpile(circ, backend)
result = sim.run(tcirc, shots=1).result()

print(result.get_counts())
