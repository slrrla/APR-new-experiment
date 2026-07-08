from qiskit import *

# Create a Quantum Circuit with 3 qubits and 3 classical bits
qc = QuantumCircuit(3, 3)

# Prepare the state to be teleported
qc.x(0)  # q -> 1
qc.barrier()

# Create entanglement between qubits 1 and 2
qc.h(1)
qc.cx(1, 2)
qc.barrier()

# Apply the teleportation protocol
qc.cx(0, 1)
qc.h(0)
qc.barrier()

# Measure qubits 0 and 1
qc.measure(0, 0)
qc.measure(1, 1)

# Apply corrections based on measurement results
qc.cx(1, 2)
qc.cz(0, 2)

# Measure qubit 2 after corrections
qc.measure(2, 2)

# Execute the circuit
backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1, memory=True).result()
result = job.get_memory()[0]

# Print results
print(result)
qc.draw()