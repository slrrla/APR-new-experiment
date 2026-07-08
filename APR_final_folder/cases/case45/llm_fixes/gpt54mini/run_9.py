from qiskit import QuantumCircuit
from qiskit_aer import Aer

qc = QuantumCircuit(1)

backend = Aer.get_backend('statevector_simulator')
result = backend.run(qc).result()
statevector = result.get_statevector(qc)

print(statevector)


from qiskit import QuantumRegister, QuantumCircuit, execute, Aer

q = QuantumRegister(1)
qc = QuantumCircuit(q)

backend = Aer.get_backend('statevector_simulator')
job = execute(qc, backend=backend)
statevector = job.result().get_statevector(qc)

print(statevector)