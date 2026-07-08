
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# registers: 3 qubits, three 1-bit classical registers
qr = QuantumRegister(3, 'q')
c0 = ClassicalRegister(1, 'c0')  # measurement of qubit 0
c1 = ClassicalRegister(1, 'c1')  # measurement of qubit 1
c2 = ClassicalRegister(1, 'c2')  # measurement of qubit 2 (final readout)
qc = QuantumCircuit(qr, c0, c1, c2)

# prepare a state on q0 to teleport (example: X on q0)
qc.x(qr[0])
qc.barrier()

# prepare Bell pair between q1 and q2
qc.h(qr[1])
qc.cx(qr[1], qr[2])
qc.barrier()

# Alice's Bell-basis measurement
qc.cx(qr[0], qr[1])
qc.h(qr[0])
qc.barrier()

# measure Alice's qubits into separate classical registers
qc.measure(qr[0], c0[0])
qc.measure(qr[1], c1[0])

# conditional corrections on Bob's qubit (q2)
qc.x(qr[2]).c_if(c1, 1)   # apply X if c1 == 1 (Alice's second bit)
qc.z(qr[2]).c_if(c0, 1)   # apply Z if c0 == 1 (Alice's first bit)
qc.barrier()

# final measurement of q2 into c2
qc.measure(qr[2], c2[0])

# run
backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1, memory=True)
result = job.result()
print(result.get_memory()[0])  # final bitstring for the single shot
print(qc.draw())
