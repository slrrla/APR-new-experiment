from qiskit import *

qc = QuantumCircuit(3, 3)

qc.x(0)  # Prepare the state to be teleported
qc.barrier()

qc.h(1)  # Create entanglement
qc.cx(1, 2)
qc.barrier()
# Next, apply the teleportation protocol.
qc.cx(0, 1)  # Apply CNOT to the state and the Bell state
qc.h(0)      
qc.barrier()
# We measure these qubits and use the classical results to perform an operation
qc.measure(0, 0)  # Measure qubit 0
qc.measure(1, 1)  # Measure qubit 1
qc.barrier()
qc.cx(1, 2)  # Use classical data to correct the state
qc.cz(0, 2)  # Use classical data to correct the state
qc.measure(2, 2)  # Measure qubit 2 now

backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1, memory=True).result()
result = job.get_memory()[0]
print(result)  # Output the result of the measurements
qc.draw()