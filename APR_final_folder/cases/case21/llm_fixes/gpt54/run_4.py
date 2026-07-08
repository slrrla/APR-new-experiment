from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer

qc = QuantumCircuit(3, 3)

# Prepare state |1> on qubit 0
qc.x(0)
qc.barrier()

# Create Bell pair between qubits 1 and 2
qc.h(1)
qc.cx(1, 2)
qc.barrier()

# Teleportation operations
qc.cx(0, 1)
qc.h(0)
qc.barrier()

# Measure qubits 0 and 1
qc.measure(0, 0)
qc.measure(1, 1)

# Classical conditional corrections on qubit 2
qc.x(2).c_if(qc.clbits[1], 1)
qc.z(2).c_if(qc.clbits[0], 1)

# Measure target qubit
qc.measure(2, 2)

backend = Aer.get_backend('aer_simulator')
compiled = transpile(qc, backend)
job = backend.run(compiled, shots=1, memory=True)
result = job.result()

print(result.get_memory()[0])
print(qc.draw())
