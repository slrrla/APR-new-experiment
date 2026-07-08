from qiskit import QuantumCircuit
from qiskit_aer import Aer

qc = QuantumCircuit(3, 3)

# Prepare the state to teleport: |1> on qubit 0
qc.x(0)
qc.barrier()

# Create Bell pair between qubits 1 and 2
qc.h(1)
qc.cx(1, 2)
qc.barrier()

# Teleportation steps
qc.cx(0, 1)
qc.h(0)
qc.barrier()

# Measure sender qubits
qc.measure(0, 0)
qc.measure(1, 1)

# Apply classically conditioned corrections to qubit 2
qc.x(2).c_if(qc.clbits[1], 1)
qc.z(2).c_if(qc.clbits[0], 1)

# Measure receiver qubit
qc.measure(2, 2)

backend = Aer.get_backend('qasm_simulator')
job = backend.run(qc, shots=1, memory=True).result()

print(job.get_memory()[0])
print(qc.draw())
