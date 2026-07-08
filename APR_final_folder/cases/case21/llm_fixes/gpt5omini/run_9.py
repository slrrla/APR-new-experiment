
from qiskit import QuantumCircuit, Aer, execute

qc = QuantumCircuit(3, 3)

# Prepare state to teleport (example: |1>)
qc.x(0)
qc.barrier()

# Prepare entangled pair between qubits 1 and 2
qc.h(1)
qc.cx(1, 2)
qc.barrier()

# Bell-measure qubits 0 and 1
qc.cx(0, 1)
qc.h(0)
qc.barrier()

# Apply corrections as quantum-controlled gates (equivalent to classical corrections)
qc.cx(1, 2)   # X on qubit2 controlled by qubit1
qc.cz(0, 2)   # Z on qubit2 controlled by qubit0
qc.barrier()

# Now measure all qubits (including teleported qubit 2)
qc.measure(0, 0)
qc.measure(1, 1)
qc.measure(2, 2)

backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1, memory=True).result()
print(job.get_memory()[0])
qc.draw()
