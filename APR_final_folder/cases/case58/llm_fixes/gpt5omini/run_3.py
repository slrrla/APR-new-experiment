from qiskit import QuantumCircuit, Aer, transpile
from qiskit.circuit.library import Diagonal, UnitaryGate

qc = QuantumCircuit(3)
diag_vals = [1, 1, -1, 1, 1, 1, 1, 1]

# Build a concrete unitary from the Diagonal gate and append it
diag_matrix = Diagonal(diag_vals).to_matrix()         # get explicit 8x8 matrix
diag_gate = UnitaryGate(diag_matrix)                 # wrap as a UnitaryGate
qc.append(diag_gate, [0, 1, 2])

# Use modern Aer simulator name; older Aer might expose 'unitary_simulator'
backend = Aer.get_backend('aer_simulator')
tqc = transpile(qc, backend)
job = backend.run(tqc)
result = job.result()
unitary = result.get_unitary(tqc, decimals=3)
print(unitary)
