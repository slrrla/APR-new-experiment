from qiskit import QuantumCircuit, transpile
from qiskit.circuit import QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator

def apply_measurement(circ):
    # Add a classical register to the existing circuit
    c = ClassicalRegister(len(circ.qubits), 'c')
    measured_circ = circ.copy()
    measured_circ.add_register(c)
    measured_circ.barrier()
    measured_circ.measure(measured_circ.qubits, c)
    return measured_circ

qr = QuantumRegister(4, 'q')
circ = QuantumCircuit(qr)

for i in range(4):
    for j in range(i + 1, 4):
        circ.cx(i, j)

qc = apply_measurement(circ)
circuits = [qc.copy() for _ in range(3)]
num_shots = int(1e6)

backend = AerSimulator(method='automatic')
transpiled = transpile(circuits, backend)

result1 = backend.run(
    transpiled,
    shots=num_shots,
    max_parallel_threads=1,
    max_parallel_experiments=1,
    max_parallel_shots=1
).result()

print(result1)

result2 = backend.run(
    transpiled,
    shots=num_shots,
    max_parallel_threads=1,
    max_parallel_experiments=3,
    max_parallel_shots=1
).result()

print(result2)
