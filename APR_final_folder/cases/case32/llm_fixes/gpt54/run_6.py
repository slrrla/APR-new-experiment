circuits = [qc for i in range(3)]


from qiskit import QuantumCircuit
from qiskit.circuit import QuantumRegister, ClassicalRegister

# Aer import differs by version; prefer qiskit_aer when available
try:
    from qiskit_aer import Aer
except ImportError:
    from qiskit import Aer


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

# IMPORTANT: create independent circuit objects
circuits = [qc.copy() for _ in range(3)]
num_shots = int(1e6)

# Run with one parallel experiment
backend = Aer.get_backend("qasm_simulator")
backend.set_options(
    method="automatic",
    max_parallel_threads=1,
    max_parallel_experiments=1,
    max_parallel_shots=1,
)
result1 = backend.run(circuits, shots=num_shots).result()
print(result1)

# Run with three parallel experiments
backend = Aer.get_backend("qasm_simulator")
backend.set_options(
    method="automatic",
    max_parallel_threads=1,
    max_parallel_experiments=3,
    max_parallel_shots=1,
)
result2 = backend.run(circuits, shots=num_shots).result()
print(result2)

# Optional: inspect counts
for i in range(3):
    print(f"Run 1, circuit {i} counts:", result1.get_counts(i))
for i in range(3):
    print(f"Run 2, circuit {i} counts:", result2.get_counts(i))


  from qiskit_aer import Aer