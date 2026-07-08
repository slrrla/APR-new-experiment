from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import Diagonal
from qiskit_aer import Aer

qc = QuantumCircuit(3)
qc.append(Diagonal([1, 1, -1, 1, 1, 1, 1, 1]), [0, 1, 2])

backend = Aer.get_backend("unitary_simulator")

# Decompose/transpile the circuit into backend-supported instructions
tqc = transpile(qc, backend=backend)

job = backend.run(tqc)
result = job.result()

print(result.get_unitary(tqc, decimals=3))


from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import Diagonal
from qiskit_aer import Aer

qc = QuantumCircuit(3)
qc.append(Diagonal([1, 1, -1, 1, 1, 1, 1, 1]), [0, 1, 2])

backend = Aer.get_backend("unitary_simulator")

# Explicitly decompose library instruction, then transpile
decomposed_qc = qc.decompose(reps=10)
tqc = transpile(decomposed_qc, backend=backend)

job = backend.run(tqc)
result = job.result()

print(result.get_unitary(tqc, decimals=3))


  from qiskit_aer import Aer