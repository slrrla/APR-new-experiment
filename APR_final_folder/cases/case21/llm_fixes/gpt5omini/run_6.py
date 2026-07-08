
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# registers
qr = QuantumRegister(3, 'q')
m0 = ClassicalRegister(1, 'm0')  # measurement of qubit 0
m1 = ClassicalRegister(1, 'm1')  # measurement of qubit 1
m2 = ClassicalRegister(1, 'm2')  # measurement of qubit 2 (final readout)
qc = QuantumCircuit(qr, m0, m1, m2)

# prepare state to teleport (|1> on q0)
qc.x(qr[0])
qc.barrier()

# create Bell pair between q1 and q2
qc.h(qr[1])
qc.cx(qr[1], qr[2])
qc.barrier()

# Bell measurement on q0 and q1 (Alice)
qc.cx(qr[0], qr[1])
qc.h(qr[0])
qc.barrier()

# measure Alice's qubits into classical bits
qc.measure(qr[0], m0[0])
qc.measure(qr[1], m1[0])

# conditional corrections on Bob's qubit (q2):
# apply X if m1 == 1, apply Z if m0 == 1
qc.x(qr[2]).c_if(m1, 1)
qc.z(qr[2]).c_if(m0, 1)

# final measurement of Bob's qubit
qc.measure(qr[2], m2[0])

# run
backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1, memory=True).result()
print(job.get_memory()[0])
print(qc.draw())
