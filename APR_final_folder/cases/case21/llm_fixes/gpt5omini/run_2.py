
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# registers
q = QuantumRegister(3, 'q')
c0 = ClassicalRegister(1, 'c0')  # measurement of q0
c1 = ClassicalRegister(1, 'c1')  # measurement of q1
c2 = ClassicalRegister(1, 'c2')  # measurement of q2 (final readout)
qc = QuantumCircuit(q, c0, c1, c2)

# prepare a state on q0 to teleport (for example, X to create |1>)
qc.x(q[0])
qc.barrier()

# create Bell pair between q1 and q2
qc.h(q[1])
qc.cx(q[1], q[2])
qc.barrier()

# Bell-basis measurement between q0 and q1
qc.cx(q[0], q[1])
qc.h(q[0])
qc.barrier()

qc.measure(q[0], c0)     # measure sender qubit 0 -> c0
qc.measure(q[1], c1)     # measure sender qubit 1 -> c1

# classically-controlled corrections on the receiver (q2)
qc.x(q[2]).c_if(c1, 1)   # if c1 == 1 apply X to q2
qc.z(q[2]).c_if(c0, 1)   # if c0 == 1 apply Z to q2

qc.barrier()
qc.measure(q[2], c2)     # final readout of the teleported qubit

# run
backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1024).result()
counts = job.get_counts()
print(counts)
