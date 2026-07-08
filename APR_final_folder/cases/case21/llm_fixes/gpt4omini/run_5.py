from qiskit import *

qc = QuantumCircuit(3, 3)

qc.x(0)  # Prepare the initial state |1⟩
qc.barrier()

qc.h(1)  # Create entanglement
qc.cx(1, 2)  
qc.barrier()

# Apply teleportation protocol
qc.cx(0, 1)  # Bell measurement on qubits 0 and 1
qc.h(0)     
qc.barrier()

# Measure qubits 0 and 1
qc.measure(0, 0)  
qc.measure(1, 1)  

# Use classical results to perform operations on qubit 2
qc.cx(1, 2)  
qc.cz(0, 2)  
qc.barrier()

# Measurement of qubit 2 should occur after the corrections
qc.measure(2, 2)

# Execute the circuit
backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1, memory=True).result()
result = job.get_memory()[0]
print(result)  # Output the result
qc.draw()