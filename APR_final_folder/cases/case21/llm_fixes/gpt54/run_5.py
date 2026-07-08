from qiskit import QuantumCircuit, ClassicalRegister, QuantumRegister, transpile
from qiskit_aer import AerSimulator

q = QuantumRegister(3, "q")
c = ClassicalRegister(3, "c")
qc = QuantumCircuit(q, c)

# Prepare state to teleport: |1>
qc.x(q[0])

# Create Bell pair between q1 and q2
qc.h(q[1])
qc.cx(q[1], q[2])

# Bell measurement on q0 and q1
qc.cx(q[0], q[1])
qc.h(q[0])

# Measure q0 and q1
qc.measure(q[0], c[0])
qc.measure(q[1], c[1])

# Apply classically conditioned corrections to q2
qc.x(q[2]).c_if(c[1], 1)
qc.z(q[2]).c_if(c[0], 1)

# Measure destination qubit
qc.measure(q[2], c[2])

backend = AerSimulator()
compiled = transpile(qc, backend)
result = backend.run(compiled, shots=1, memory=True).result()

print(result.get_memory()[0])
print(qc.draw())
