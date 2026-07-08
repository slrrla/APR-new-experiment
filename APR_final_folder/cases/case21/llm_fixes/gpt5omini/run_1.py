
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# registers
qr = QuantumRegister(3, 'q')
cr = ClassicalRegister(3, 'c')
qc = QuantumCircuit(qr, cr)

# prepare state |1> on q0
qc.x(qr[0])
qc.barrier()

# create Bell pair between q1 and q2
qc.h(qr[1])
qc.cx(qr[1], qr[2])
qc.barrier()

# Bell measurement of q0 and q1
qc.cx(qr[0], qr[1])
qc.h(qr[0])
qc.barrier()

# measure q0 -> c0 and q1 -> c1
qc.measure(qr[0], cr[0])
qc.measure(qr[1], cr[1])

# classically-controlled corrections on q2
# apply X on q2 if measurement of q1 (cr[1]) is 1
qc.x(qr[2]).c_if(cr[1], 1)
# apply Z on q2 if measurement of q0 (cr[0]) is 1
qc.z(qr[2]).c_if(cr[0], 1)

qc.barrier()
# measure teleported qubit q2 -> c2
qc.measure(qr[2], cr[2])

# run
backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1, memory=True)
result = job.result()
print(result.get_memory())  # shows classical register values for each shot

# optionally draw circuit
print(qc.draw())
