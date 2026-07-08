from qiskit import QuantumCircuit, transpile
from qiskit.circuit import QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator

def apply_measurement(circ):
    qc = circ.copy()
    c = ClassicalRegister(len(qc.qubits), 'c')
    qc.add_register(c)
    qc.barrier(qc.qubits)
    qc.measure(qc.qubits, c)
    return qc

qr = QuantumRegister(4, "q")
circ = QuantumCircuit(qr)

for i in range(4):
    for j in range(i + 1, 4):
        circ.cx(i, j)

qc = apply_measurement(circ)
circuits = [qc.copy() for _ in range(3)]
num_shots = int(1e6)

backend = AerSimulator()
backend.set_options(
    method='automatic',
    max_parallel_threads=1,
    max_parallel_experiments=1,
    max_parallel_shots=1
)
tcircuits = transpile(circuits, backend)
result = backend.run(tcircuits, shots=num_shots).result()
print(result)

backend = AerSimulator()
backend.set_options(
    method='automatic',
    max_parallel_threads=1,
    max_parallel_experiments=3,
    max_parallel_shots=1
)
tcircuits = transpile(circuits, backend)
result = backend.run(tcircuits, shots=num_shots).result()
print(result)
