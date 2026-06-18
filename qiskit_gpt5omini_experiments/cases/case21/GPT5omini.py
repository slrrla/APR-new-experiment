from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# registers
q = QuantumRegister(3, 'q')
c0 = ClassicalRegister(1, 'c0')  # measurement of q0
c1 = ClassicalRegister(1, 'c1')  # measurement of q1
c2 = ClassicalRegister(1, 'c2')  # final measurement of q2
qc = QuantumCircuit(q, c0, c1, c2)

# prepare |1> on q0 (state to teleport)
qc.x(q[0])
qc.barrier()

# create Bell pair between q1 and q2
qc.h(q[1])
qc.cx(q[1], q[2])
qc.barrier()

# sender entangling steps
qc.cx(q[0], q[1])
qc.h(q[0])
qc.barrier()

# measure sender qubits into classical bits
qc.measure(q[0], c0)
qc.measure(q[1], c1)

# apply corrections on receiver conditioned on classical results
qc.x(q[2]).c_if(c1, 1)   # apply X if measurement of q1 was 1
qc.z(q[2]).c_if(c0, 1)   # apply Z if measurement of q0 was 1

# measure receiver into c2
qc.measure(q[2], c2)

# run
backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1, memory=True).result()
print(job.get_memory()[0])
print(qc.draw())
