from qiskit import QuantumCircuit, Aer, execute

qc = QuantumCircuit(3, 3)

# Prepare the input state on qubit 0
qc.x(0)
qc.barrier()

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

# Apply corrections conditionally on the classical measurement results
qc.z(2).c_if(qc.cregs[0], 1)   # if c == 1, apply Z correction
qc.x(2).c_if(qc.cregs[0], 2)   # if c == 2, apply X correction
qc.x(2).c_if(qc.cregs[0], 3)   # if c == 3, apply X correction (depending on bit ordering)

# Measure the teleported qubit
qc.measure(2, 2)

backend = Aer.get_backend('qasm_simulator')
result = execute(qc, backend, shots=1, memory=True).result()

print(result.get_memory()[0])
print(qc.draw())
