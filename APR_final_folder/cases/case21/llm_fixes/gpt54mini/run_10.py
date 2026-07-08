from qiskit import QuantumCircuit
from qiskit_aer import Aer

qc = QuantumCircuit(3, 3)

qc.x(0)  # Prepare the initial state
qc.barrier()

qc.h(1)  # Create Bell pair
qc.cx(1, 2)
qc.barrier()

# Apply the teleportation protocol
qc.cx(0, 1)
qc.h(0)
qc.barrier()

# Measure the qubits
qc.measure(0, 0)
qc.measure(1, 1)

# Apply corrections based on measurement results
qc.cx(1, 2)
qc.cz(0, 2)

# Now measure qubit 2 after corrections
qc.measure(2, 2)

backend = Aer.get_backend('qasm_simulator')
job = backend.run(qc, shots=1, memory=True).result()
result = job.get_memory()[0]

print(result)  # Output the result of the measurements
qc.draw()