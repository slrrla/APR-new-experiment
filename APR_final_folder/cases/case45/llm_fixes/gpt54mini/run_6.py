from qiskit import QuantumRegister, QuantumCircuit
from qiskit_aer import Aer
from qiskit import transpile

q = QuantumRegister(1)
qc = QuantumCircuit(q)

backend = Aer.get_backend('statevector_simulator')
tqc = transpile(qc, backend)
job = backend.run(tqc)
result = job.result()

statevector = result.get_statevector(tqc)
print(statevector)


from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

qc = QuantumCircuit(1)
sv = Statevector.from_instruction(qc)
print(sv)