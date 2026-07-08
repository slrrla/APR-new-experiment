from qiskit import QuantumCircuit
from qiskit.circuit import QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator

def apply_measurement(circ: QuantumCircuit) -> QuantumCircuit:
    qc = circ.copy()
    c = ClassicalRegister(qc.num_qubits, "c")
    qc.add_register(c)
    qc.barrier(range(qc.num_qubits))
    qc.measure(range(qc.num_qubits), c)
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

# Run 1: serial experiments
backend1 = AerSimulator()
backend1.set_options(
    method="automatic",
    max_parallel_threads=1,
    max_parallel_experiments=1,
    max_parallel_shots=1,
)
result1 = backend1.run(circuits, shots=num_shots).result()
print(result1)

# Run 2: allow parallel experiments
backend2 = AerSimulator()
backend2.set_options(
    method="automatic",
    max_parallel_threads=1,
    max_parallel_experiments=3,
    max_parallel_shots=1,
)
result2 = backend2.run(circuits, shots=num_shots).result()
print(result2)


    backend = Aer.get_backend("qasm_simulator")
    backend.set_options(...)
    result = backend.run(circuits, shots=num_shots).result()