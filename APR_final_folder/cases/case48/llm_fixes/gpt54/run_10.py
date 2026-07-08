from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Use the appropriate fake backend import for your installed Qiskit version.
# Try this first for newer setups:
try:
    from qiskit_ibm_runtime.fake_provider import FakeAlmadenV2
    backend = FakeAlmadenV2()
except ImportError:
    # Fallback for some versions
    from qiskit.providers.fake_provider import FakeAlmaden
    backend = FakeAlmaden()

# Build circuit
circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

# Transpile against the fake backend to respect its topology/basis gates
transpiled = transpile(circ, backend=backend)

# Simulate the transpiled circuit
sim = AerSimulator()
result = sim.run(transpiled, shots=1024).result()
counts = result.get_counts()

print("Transpiled circuit:")
print(transpiled)
print("Counts:", counts)