from qiskit import QuantumCircuit
from qiskit.circuit import QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator

def apply_measurement(circ: QuantumCircuit) -> QuantumCircuit:
    n = circ.num_qubits
    qc = circ.copy()
    c = ClassicalRegister(n, "c")
    qc.add_register(c)
    qc.barrier(range(n))
    qc.measure(range(n), range(n))
    return qc

# Build circuit
qr = QuantumRegister(4, "q")
circ = QuantumCircuit(qr)

for i in range(4):
    for j in range(i + 1, 4):
        circ.cx(i, j)

qc = apply_measurement(circ)
circuits = [qc.copy() for _ in range(3)]
num_shots = int(1e6)

# Case 1: serial experiments
backend = AerSimulator()
backend.set_options(
    method="automatic",
    max_parallel_threads=1,
    max_parallel_experiments=1,
    max_parallel_shots=1,
)
result1 = backend.run(circuits, shots=num_shots).result()
print(result1)

# Case 2: parallel experiments
backend = AerSimulator()
backend.set_options(
    method="automatic",
    max_parallel_threads=1,
    max_parallel_experiments=3,
    max_parallel_shots=1,
)
result2 = backend.run(circuits, shots=num_shots).result()
print(result2)


    backend.set_options(...)
    backend.run(circuits, shots=num_shots)