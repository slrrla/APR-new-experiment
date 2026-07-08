from qiskit import QuantumRegister, QuantumCircuit
from qiskit_aer import AerSimulator

q = QuantumRegister(1, "q")
qc = QuantumCircuit(q)

# Save the final statevector so the simulator returns it
qc.save_statevector()

backend = AerSimulator(method="statevector")
job = backend.run(qc)
result = job.result()

statevector = result.get_statevector(qc)
print(statevector)


- Alternative modern approach for this simple case: