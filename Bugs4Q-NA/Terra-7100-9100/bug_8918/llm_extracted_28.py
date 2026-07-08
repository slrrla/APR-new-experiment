from qiskit import QuantumCircuit, Aer, transpile
from qiskit.circuit.library import Diagonal

qc = QuantumCircuit(3)
# Correct the diagonal input to match expected unitary size
qc.append(Diagonal([1, 1, -1, 1, 1, 1, 1, 1]), [0, 1, 2])
# Use unitary simulator correctly with jobs and counting results
backend = Aer.get_backend('unitary_simulator')
# Transpile the circuit for the chosen backend
transpiled_qc = transpile(qc, backend)
job = backend.run(transpiled_qc)
print(job.result().get_unitary(transpiled_qc, decimals=3))