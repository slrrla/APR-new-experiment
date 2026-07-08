from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import Diagonal

qc = QuantumCircuit(3)
qc.append(Diagonal([1, 1, -1, 1, 1, 1, 1, 1]), [0, 1, 2])

backend = Aer.get_backend("unitary_simulator")

# Decompose/transpile the abstract Diagonal instruction into supported gates
tqc = transpile(qc, backend=backend)

job = backend.run(tqc)
result = job.result()

print(result.get_unitary(tqc, decimals=3))


from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.circuit.library import Diagonal

qc = QuantumCircuit(3)
qc.append(Diagonal([1, 1, -1, 1, 1, 1, 1, 1]), [0, 1, 2])

# Explicitly decompose the library gate
qc = qc.decompose()

backend = Aer.get_backend("unitary_simulator")
tqc = transpile(qc, backend=backend)

job = backend.run(tqc)
print(job.result().get_unitary(tqc, decimals=3))


  from qiskit_aer import Aer