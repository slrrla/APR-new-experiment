
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# registers: 3 qubits, and three 1-bit classical registers (c0,c1 for Alice, c2 for receiver)
q = QuantumRegister(3, 'q')
c0 = ClassicalRegister(1, 'c0')  # will store measurement of q0
c1 = ClassicalRegister(1, 'c1')  # will store measurement of q1
c2 = ClassicalRegister(1, 'c2')  # will store measurement of q2 (receiver)
qc = QuantumCircuit(q, c0, c1, c2)

# Prepare an example state to teleport: put |1> on q0
qc.x(q[0])
qc.barrier()

# Prepare entangled pair between q1 and q2
qc.h(q[1])
qc.cx(q[1], q[2])
qc.barrier()

# Bell measurement between q0 (message) and q1 (Alice's half)
qc.cx(q[0], q[1])
qc.h(q[0])
qc.barrier()

# Measure Alice's qubits into classical bits c0, c1
qc.measure(q[0], c0)
qc.measure(q[1], c1)

# Classical feed-forward: apply corrections to q2 conditioned on measurement outcomes
# If c1 == 1 apply X to q2
qc.x(q[2]).c_if(c1, 1)
# If c0 == 1 apply Z to q2
qc.z(q[2]).c_if(c0, 1)

# Finally measure the receiver qubit into c2
qc.measure(q[2], c2)

# Execute
backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1, memory=True).result()
print("measurement (c0 c1 c2):", job.get_memory())  # memory holds bitstrings as strings
# Optional: show circuit
print(qc.draw())
