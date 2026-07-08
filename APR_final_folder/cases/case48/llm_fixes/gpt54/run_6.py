from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Build circuit
circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

# Use a supported simulator backend
backend_sim = AerSimulator()

# Transpile for the simulator
tcirc = transpile(circ, backend_sim)

# Run
result = backend_sim.run(tcirc, shots=1024).result()
counts = result.get_counts()

print("Counts:", counts)


from qiskit import QuantumCircuit, transpile, schedule
from qiskit.test.mock import FakeAlmaden

backend = FakeAlmaden()

circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

# Important: transpile before scheduling
tcirc = transpile(circ, backend)

sched = schedule(tcirc, backend, method="as_late_as_possible")
print(sched)