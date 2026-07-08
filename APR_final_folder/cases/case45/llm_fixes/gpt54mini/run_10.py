from qiskit import QuantumRegister, QuantumCircuit, transpile
from qiskit_aer import AerSimulator

q = QuantumRegister(1, name="q")
qc = QuantumCircuit(q)

backend = AerSimulator(method="statevector")
tqc = transpile(qc, backend)

result = backend.run(tqc).result()
statevector = result.get_statevector(tqc)

print(statevector)