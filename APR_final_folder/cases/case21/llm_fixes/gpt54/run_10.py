qc.measure(0, 0)
qc.measure(1, 1)


qc.cx(1, 2)
qc.cz(0, 2)


job = backend.run(qc, shots=1, memory=True).result()


from qiskit import QuantumCircuit, ClassicalRegister, QuantumRegister, transpile
from qiskit_aer import Aer

# Quantum and classical registers
q = QuantumRegister(3, "q")
c = ClassicalRegister(3, "c")
qc = QuantumCircuit(q, c)

# Prepare the state to teleport: |1> on q0
qc.x(q[0])
qc.barrier()

# Create Bell pair between q1 and q2
qc.h(q[1])
qc.cx(q[1], q[2])
qc.barrier()

# Teleportation steps
qc.cx(q[0], q[1])
qc.h(q[0])
qc.barrier()

# Measure sender qubits
qc.measure(q[0], c[0])
qc.measure(q[1], c[1])

# Classical feed-forward corrections on receiver qubit q2
# If c1 == 1, apply X
# If c0 == 1, apply Z
qc.x(q[2]).c_if(c, 0b010)  # c1 = 1, others 0
qc.x(q[2]).c_if(c, 0b011)  # c1 = 1, c0 = 1

qc.z(q[2]).c_if(c, 0b001)  # c0 = 1, others 0
qc.z(q[2]).c_if(c, 0b011)  # c0 = 1, c1 = 1

# Measure teleported qubit
qc.measure(q[2], c[2])

backend = Aer.get_backend("qasm_simulator")
tqc = transpile(qc, backend)
job = backend.run(tqc, shots=1000, memory=True)
result = job.result()

print("Counts:", result.get_counts())
print("Sample memory:", result.get_memory()[:10])
print(qc.draw())