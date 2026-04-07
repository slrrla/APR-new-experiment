from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

qc = QuantumCircuit(3, 3)
qc.x(0)       # State to teleport: |1>
qc.barrier()
qc.h(1)
qc.cx(1, 2)   # Bell pair
qc.barrier()
qc.cx(0, 1)
qc.h(0)
qc.barrier()
qc.measure(0, 0)
qc.measure(1, 1)
qc.cx(1, 2)
qc.cz(0, 2)

# BUG: execute first, then try to add measurement
backend = AerSimulator()
result = backend.run(qc, shots=1, memory=True).result()
memory = result.get_memory()

# This measurement is added after execution - has no effect
qc.measure(2, 2)
print(memory)
