from qiskit import QuantumCircuit, ClassicalRegister, QuantumRegister
from qiskit_aer import Aer

# 3 qubits, 3 classical bits
qreg = QuantumRegister(3, "q")
creg = ClassicalRegister(3, "c")
qc = QuantumCircuit(qreg, creg)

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

# Measure sender qubits
qc.measure(0, 0)
qc.measure(1, 1)

# Apply classical corrections to qubit 2
# If c1 == 1, apply X to qubit 2
# If c0 == 1, apply Z to qubit 2
qc.x(2).c_if(creg[1], 1)
qc.z(2).c_if(creg[0], 1)

# Measure receiver qubit
qc.measure(2, 2)

backend = Aer.get_backend("qasm_simulator")
job = backend.run(qc, shots=1, memory=True)
result = job.result()

print("Memory:", result.get_memory()[0])
print(qc.draw())