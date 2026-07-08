
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

# registers
qr = QuantumRegister(3, 'q')
c0 = ClassicalRegister(1, 'c0')  # measurement of q0
c1 = ClassicalRegister(1, 'c1')  # measurement of q1
c2 = ClassicalRegister(1, 'c2')  # measurement of q2 (teleported)
qc = QuantumCircuit(qr, c0, c1, c2)

# prepare state to teleport on q0 (example: |1>)
qc.x(qr[0])
qc.barrier()

# prepare entangled pair between q1 and q2
qc.h(qr[1])
qc.cx(qr[1], qr[2])
qc.barrier()

# Bell measurement of q0 and q1
qc.cx(qr[0], qr[1])
qc.h(qr[0])
qc.barrier()

# measure q0->c0 and q1->c1
qc.measure(qr[0], c0[0])
qc.measure(qr[1], c1[0])

# classically-controlled corrections on q2
qc.x(qr[2]).c_if(c1, 1)   # apply X if measurement of q1 was 1
qc.z(qr[2]).c_if(c0, 1)   # apply Z if measurement of q0 was 1

# final measurement of teleported qubit
qc.measure(qr[2], c2[0])

# run
backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1, memory=True).result()
print(job.get_memory()[0])  # memory bitstring for registers in order added
qc.draw()
