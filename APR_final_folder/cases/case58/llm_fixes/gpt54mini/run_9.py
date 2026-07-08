from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import Diagonal

# Build circuit
qc = QuantumCircuit(3)
qc.append(Diagonal([1, 1, -1, 1, 1, 1, 1, 1]), [0, 1, 2])

# Use Aer backend and transpile for compatibility
backend = Aer.get_backend("unitary_simulator")
tqc = transpile(qc, backend)

# Run and extract unitary
job = backend.run(tqc)
unitary = job.result().get_unitary(tqc, decimals=3)
print(unitary)