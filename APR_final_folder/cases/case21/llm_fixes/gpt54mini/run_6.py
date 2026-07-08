from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.primitives import Sampler

qc = QuantumCircuit(3, 3)

qc.x(0) # q -> 1
qc.barrier()

qc.h(1)
qc.cx(1, 2)
qc.barrier()
# Next, apply the teleportation protocol.
qc.cx(0, 1)
qc.h(0)
qc.barrier()
# We measure these qubits and use the classical results to perform an operation
qc.measure(0, 0)
qc.measure(1, 1)
# Measure qubit 2 before running the job
qc.measure(2, 2)
qc.cx(1, 2)
qc.cz(0, 2)

backend = Aer.get_backend('qasm_simulator')
# Run the circuit and retrieve results
job = backend.run(qc, shots=1, memory=True).result()
result = job.get_memory()[0]
print(result) # prints the measurement results for all qubits
qc.draw()