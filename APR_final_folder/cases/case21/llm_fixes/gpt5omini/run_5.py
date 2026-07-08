
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# registers
q = QuantumRegister(3, 'q')
c0 = ClassicalRegister(1, 'c0')   # will hold measurement of q0
c1 = ClassicalRegister(1, 'c1')   # will hold measurement of q1
c2 = ClassicalRegister(1, 'c2')   # will hold measurement of q2 (final)
qc = QuantumCircuit(q, c0, c1, c2)

# prepare state to teleport on q0
qc.x(q[0])            # prepare |1> on q0 for demonstration
qc.barrier()

# create Bell pair between q1 and q2
qc.h(q[1])
qc.cx(q[1], q[2])
qc.barrier()

# Alice's Bell-basis operation
qc.cx(q[0], q[1])
qc.h(q[0])
qc.barrier()

# measure Alice's qubits into classical bits
qc.measure(q[0], c0[0])   # c0 holds measurement of q0
qc.measure(q[1], c1[0])   # c1 holds measurement of q1

# classical corrections on Bob's qubit q2
# if c1 == 1 apply X to q2
qc.x(q[2]).c_if(c1, 1)
# if c0 == 1 apply Z to q2
qc.z(q[2]).c_if(c0, 1)

qc.barrier()
# measure Bob's qubit to read out teleported state
qc.measure(q[2], c2[0])

# run
backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1, memory=True).result()
print(job.get_memory()[0])   # read classical register string (c0,c1,c2 ordering)
# optional: qc.draw()
