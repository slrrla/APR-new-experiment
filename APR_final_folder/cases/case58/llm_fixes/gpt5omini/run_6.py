
from qiskit import QuantumCircuit, Aer
from qiskit.circuit.library import Diagonal
from qiskit.extensions import UnitaryGate

# build the explicit unitary matrix for the diagonal
diag = Diagonal([1, 1, -1, 1, 1, 1, 1, 1])
mat = diag.to_matrix()

# create a unitary gate from that matrix and append it
qc = QuantumCircuit(3)
u_gate = UnitaryGate(mat, label="diag3")
qc.append(u_gate, [0, 1, 2])

# run on the unitary simulator (or use AerSimulator(method='unitary') as explained below)
backend = Aer.get_backend('unitary_simulator')
job = backend.run(qc)
print(job.result().get_unitary(qc, decimals=3))
