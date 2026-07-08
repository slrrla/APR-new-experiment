from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library import Diagonal
from qiskit_aer import Aer

qc = QuantumCircuit(3)
qc.append(Diagonal([1, 1, -1, 1, 1, 1, 1, 1]), [0, 1, 2])

backend = Aer.get_backend("unitary_simulator")

# Transpile so the Diagonal instruction is decomposed into simulator-supported gates
tqc = transpile(qc, backend)

job = backend.run(tqc)
unitary = job.result().get_unitary(tqc, decimals=3)
print(unitary)


from qiskit import QuantumCircuit
from qiskit.circuit.library import Diagonal
from qiskit_aer import Aer

qc = QuantumCircuit(3)
qc.append(Diagonal([1, 1, -1, 1, 1, 1, 1, 1]), [0, 1, 2])

# Explicitly decompose library instruction
qc = qc.decompose(reps=10)

backend = Aer.get_backend("unitary_simulator")
job = backend.run(qc)
print(job.result().get_unitary(qc, decimals=3))


  from qiskit_aer import Aer