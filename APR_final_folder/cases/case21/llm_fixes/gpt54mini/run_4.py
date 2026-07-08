from qiskit import QuantumCircuit, Aer, execute

qc = QuantumCircuit(3, 3)

# Prepare state on qubit 0
qc.x(0)

# Create Bell pair between qubits 1 and 2
qc.h(1)
qc.cx(1, 2)
qc.barrier()

# Bell measurement on qubits 0 and 1
qc.cx(0, 1)
qc.h(0)
qc.barrier()

# Measure qubits 0 and 1
qc.measure(0, 0)
qc.measure(1, 1)

# Classically controlled teleportation corrections
qc.z(2).c_if(qc.clbits[0], 1)  # if bit 0 == 1, apply Z to qubit 2
qc.x(2).c_if(qc.clbits[1], 1)  # if bit 1 == 1, apply X to qubit 2

# Measure teleported qubit
qc.measure(2, 2)

backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend=backend, shots=1, memory=True).result()

print(job.get_memory()[0])
print(qc.draw())
