
from qiskit import QuantumCircuit, ClassicalRegister, Aer, execute

# classical registers: one bit for each measurement result
c0 = ClassicalRegister(1, 'm0')  # measurement of qubit 0
c1 = ClassicalRegister(1, 'm1')  # measurement of qubit 1
c2 = ClassicalRegister(1, 'mb')  # measurement of qubit 2 (final)

qc = QuantumCircuit(3, c0, c1, c2)

# prepare state to teleport on qubit 0
qc.x(0)
qc.barrier()

# prepare Bell pair between qubit 1 and 2
qc.h(1)
qc.cx(1, 2)
qc.barrier()

# Bell measurement between qubit 0 (message) and qubit 1 (Alice's half)
qc.cx(0, 1)
qc.h(0)
qc.barrier()

# measure the two qubits and store results in classical bits
qc.measure(0, c0[0])
qc.measure(1, c1[0])

# apply classically-controlled corrections on qubit 2
# If c1 == 1 apply X; if c0 == 1 apply Z
qc.x(2).c_if(c1, 1)
qc.z(2).c_if(c0, 1)

# measure the teleported qubit
qc.measure(2, c2[0])

backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1, memory=True).result()
print(job.get_memory()[0])

# (Optionally) qc.draw() to inspect the final circuit
