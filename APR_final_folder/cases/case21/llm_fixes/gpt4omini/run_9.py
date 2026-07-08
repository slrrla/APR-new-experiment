from qiskit import *

qc = QuantumCircuit(3, 3)

qc.x(0)  # Prepare the initial state |1> for qubit 0
qc.barrier()

qc.h(1)  # Prepare qubit 1 in superposition
qc.cx(1, 2)  # Create entanglement between qubits 1 and 2
qc.barrier()

# Apply the teleportation protocol.
qc.cx(0, 1)  # CNOT from qubit 0 to qubit 1
qc.h(0)  # Hadamard on qubit 0
qc.barrier()

# Measure qubits 0 and 1
qc.measure(0, 0)
qc.measure(1, 1)

# Based on measurements, apply corrections to qubit 2
qc.cx(1, 2)
qc.cz(0, 2)
qc.measure(2, 2)  # Measure qubit 2 after applying corrections

backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1, memory=True).result()
result = job.get_memory()[0]
print(result)  # Print the result of the measurement
qc.draw()