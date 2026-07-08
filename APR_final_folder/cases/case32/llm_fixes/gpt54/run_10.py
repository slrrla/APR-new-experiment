from qiskit import QuantumCircuit
from qiskit.circuit import QuantumRegister, ClassicalRegister

# Prefer qiskit_aer in modern Qiskit installations
from qiskit_aer import Aer


def apply_measurement(circ: QuantumCircuit) -> QuantumCircuit:
    """Return a copy of circ with full-register measurement added."""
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

# First backend configuration
backend1 = Aer.get_backend("qasm_simulator")
backend1.set_options(
    method="automatic",
    max_parallel_threads=1,
    max_parallel_experiments=1,
    max_parallel_shots=1,
)
result1 = backend1.run(circuits, shots=num_shots).result()
print(result1)

# Second backend configuration
backend2 = Aer.get_backend("qasm_simulator")
backend2.set_options(
    method="automatic",
    max_parallel_threads=1,
    max_parallel_experiments=3,
    max_parallel_shots=1,
)
result2 = backend2.run(circuits, shots=num_shots).result()
print(result2)


  from qiskit_aer import QasmSimulator
  backend = QasmSimulator()