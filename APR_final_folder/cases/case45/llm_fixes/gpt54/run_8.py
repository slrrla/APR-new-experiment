from qiskit import QuantumRegister, QuantumCircuit
from qiskit.quantum_info import Statevector

q = QuantumRegister(1, "q")
qc = QuantumCircuit(q)

# Get the final statevector directly from the circuit
state = Statevector.from_instruction(qc)

print(state)
print(state.data)


from qiskit import QuantumRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

q = QuantumRegister(1, "q")
qc = QuantumCircuit(q)

backend = Aer.get_backend("statevector_simulator")
tqc = transpile(qc, backend)
result = backend.run(tqc).result()
state = result.get_statevector(tqc)

print(state)