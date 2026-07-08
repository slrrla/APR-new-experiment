from qiskit import QuantumCircuit
from qiskit.providers.fake_provider import FakeAlmaden
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel

circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

backend = FakeAlmaden()
noise_model = NoiseModel.from_backend(backend)

simulator = AerSimulator(noise_model=noise_model)
result = simulator.run(circ, shots=1).result()

print(result.get_counts())
