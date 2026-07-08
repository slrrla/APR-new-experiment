from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer

def apply_measurement(circ):
    qc = circ.copy()
    c = ClassicalRegister(qc.num_qubits, 'c')
    qc.add_register(c)
    qc.barrier(range(qc.num_qubits))
    qc.measure(range(qc.num_qubits), c)
    return qc

qr = QuantumRegister(4, 'q')
circ = QuantumCircuit(qr)

for i in range(4):
    for j in range(i + 1, 4):
        circ.cx(i, j)

qc = apply_measurement(circ)
circuits = [qc.copy() for _ in range(3)]
num_shots = int(1e6)

backend = Aer.get_backend('aer_simulator')
backend.set_options(
    method='automatic',
    max_parallel_threads=1,
    max_parallel_experiments=1,
    max_parallel_shots=1
)

tcircuits = transpile(circuits, backend)
result1 = backend.run(tcircuits, shots=num_shots).result()
print(result1)

backend = Aer.get_backend('aer_simulator')
backend.set_options(
    method='automatic',
    max_parallel_threads=1,
    max_parallel_experiments=3,
    max_parallel_shots=1
)

tcircuits = transpile(circuits, backend)
result2 = backend.run(tcircuits, shots=num_shots).result()
print(result2)
