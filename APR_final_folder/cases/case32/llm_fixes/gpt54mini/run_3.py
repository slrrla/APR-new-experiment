from qiskit import QuantumCircuit, transpile
from qiskit.circuit import QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator

# Build the circuit
qr = QuantumRegister(4, 'q')
cr = ClassicalRegister(4, 'c')
circ = QuantumCircuit(qr, cr)

for i in range(4):
    for j in range(i + 1, 4):
        circ.cx(qr[i], qr[j])

circ.barrier()
circ.measure(qr, cr)

# Duplicate the circuit 3 times
circuits = [circ.copy() for _ in range(3)]
num_shots = int(1e6)

backend = AerSimulator(method="automatic")
transpiled = transpile(circuits, backend)

# First run
backend.set_options(max_parallel_threads=1,
                    max_parallel_experiments=1,
                    max_parallel_shots=1)
result1 = backend.run(transpiled, shots=num_shots).result()
print(result1)

# Second run
backend.set_options(max_parallel_threads=1,
                    max_parallel_experiments=3,
                    max_parallel_shots=1)
result2 = backend.run(transpiled, shots=num_shots).result()
print(result2)
