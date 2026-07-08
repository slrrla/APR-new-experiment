import qiskit
from qiskit import transpile
from qiskit.test.mock import FakeAlmaden
from qiskit import Aer, execute
from qiskit import QuantumCircuit

# Mock backend
backend = FakeAlmaden()

circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

# Transpile for the backend
transpiled_circ = transpile(circ, backend)

# Execute the circuit directly on the mock backend
job = execute(transpiled_circ, backend, shots=1)
result = job.result()
counts = result.get_counts(circ)
print("Measurement results:", counts)