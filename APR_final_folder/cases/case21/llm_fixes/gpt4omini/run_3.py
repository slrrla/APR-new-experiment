from qiskit import *

qc = QuantumCircuit(3, 3)

qc.x(0)  # Prepare the state to teleport (|1⟩ state)
qc.barrier()

qc.h(1)  # Prepare entangled state
qc.cx(1, 2)
qc.barrier()

# Apply the teleportation protocol
qc.cx(0, 1)
qc.h(0)
qc.barrier()

# Measure qubits 0 and 1
qc.measure(0, 0)
qc.measure(1, 1)

# Now apply the conditional operations based on the measurement results
qc.cx(1, 2)
qc.cz(0, 2)

# Measure qubit 2 after applying the conditional operations
qc.measure(2, 2)

# Set up the backend and execute the circuit
backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1, memory=True).result()

# Print the result of the measurement
result = job.get_memory()[0]
print(result)
qc.draw()