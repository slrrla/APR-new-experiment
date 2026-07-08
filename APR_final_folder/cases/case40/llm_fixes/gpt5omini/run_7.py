
from qiskit import QuantumCircuit, Aer, transpile

# build circuit
qc = QuantumCircuit(2)
# start in |00>, prepare |01> by flipping qubit 1
qc.x(1)

# apply Hadamard to both qubits
qc.h([0, 1])

# CNOT with qubit 0 as control and qubit 1 as target
qc.cx(0, 1)

# Hadamard to both qubits again
qc.h([0, 1])

# get unitary from Aer unitary simulator
backend = Aer.get_backend('unitary_simulator')
tqc = transpile(qc, backend)
job = backend.run(tqc)
result = job.result()
# request the unitary for the transpiled circuit
unitary = result.get_unitary(tqc)
print(unitary)
