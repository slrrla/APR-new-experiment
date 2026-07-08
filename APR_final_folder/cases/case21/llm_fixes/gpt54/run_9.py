from qiskit import QuantumCircuit, ClassicalRegister, QuantumRegister
from qiskit_aer import Aer

# Registers
q = QuantumRegister(3, "q")
c = ClassicalRegister(3, "c")
qc = QuantumCircuit(q, c)

# Prepare the state to teleport: |1> on qubit 0
qc.x(q[0])
qc.barrier()

# Create Bell pair between qubits 1 and 2
qc.h(q[1])
qc.cx(q[1], q[2])
qc.barrier()

# Teleportation protocol
qc.cx(q[0], q[1])
qc.h(q[0])
qc.barrier()

# Measure sender qubits
qc.measure(q[0], c[0])
qc.measure(q[1], c[1])

# Apply classical corrections to receiver qubit
qc.x(q[2]).c_if(c[1], 1)
qc.z(q[2]).c_if(c[0], 1)

# Measure receiver qubit
qc.measure(q[2], c[2])

# Execute
backend = Aer.get_backend("aer_simulator")
job = backend.run(qc, shots=1, memory=True)
result = job.result()

print("Memory:", result.get_memory())
print(qc.draw())