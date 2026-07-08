from qiskit import *

qc = QuantumCircuit(3, 3)

qc.x(0)  # q -> 1
qc.barrier()

qc.h(1)
qc.cx(1, 2)
qc.barrier()

# Next, apply the teleportation protocol.
qc.cx(0, 1)
qc.h(0)
qc.barrier()

# Measure these qubits and use the classical results to perform an operation
qc.measure(0, 0)
qc.measure(1, 1)

# Perform operations based on the measurement results
qc.cx(1, 2)
qc.cz(0, 2)

# Measure qubit 2 now, after its state is determined
qc.measure(2, 2)

backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1, memory=True).result()
result = job.get_memory()[0]

print(result)  # Output the result
qc.draw()