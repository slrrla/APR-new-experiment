from qiskit import QuantumCircuit
from qiskit_aer import Aer

# Create circuit with 3 qubits and 3 classical bits
qc = QuantumCircuit(3, 3)

# Prepare the state to teleport: |1> on qubit 0
qc.x(0)
qc.barrier()

# Create Bell pair between qubits 1 and 2
qc.h(1)
qc.cx(1, 2)
qc.barrier()

# Bell measurement part of teleportation
qc.cx(0, 1)
qc.h(0)
qc.barrier()

# Measure qubits 0 and 1
qc.measure(0, 0)
qc.measure(1, 1)

# Apply classically conditioned corrections to qubit 2
# If c1 == 1, apply X to qubit 2
# If c0 == 1, apply Z to qubit 2
qc.x(2).c_if(qc.cregs[0], 0b010)  # classical bit 1 set
qc.z(2).c_if(qc.cregs[0], 0b001)  # classical bit 0 set

# Measure the teleported qubit
qc.measure(2, 2)

backend = Aer.get_backend("qasm_simulator")
job = backend.run(qc, shots=1024, memory=True)
result = job.result()

print("Counts:", result.get_counts())
print("Sample memory:", result.get_memory()[:10])
print(qc.draw())