
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# Registers
q = QuantumRegister(3, 'q')
c0 = ClassicalRegister(1, 'c0')  # measurement for q0
c1 = ClassicalRegister(1, 'c1')  # measurement for q1
c2 = ClassicalRegister(1, 'c2')  # final readout for q2

qc = QuantumCircuit(q, c0, c1, c2)

# Prepare state to teleport on q0
qc.x(q[0])            # example state |1>
qc.barrier()

# Create Bell pair between q1 and q2
qc.h(q[1])
qc.cx(q[1], q[2])
qc.barrier()

# Bell measurement on q0 and q1
qc.cx(q[0], q[1])
qc.h(q[0])
qc.barrier()
qc.measure(q[0], c0)
qc.measure(q[1], c1)

# Classical corrections on q2 (use classical results)
qc.x(q[2]).c_if(c1, 1)   # if measurement of q1 is 1, apply X on q2
qc.z(q[2]).c_if(c0, 1)   # if measurement of q0 is 1, apply Z on q2

# Measure the teleported qubit
qc.measure(q[2], c2)

# Run
backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1, memory=True).result()
print("measurement result (c2):", job.get_memory()[0])
print(qc.draw())
