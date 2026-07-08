from qiskit import QuantumCircuit
from qiskit.circuit import QuantumRegister, ClassicalRegister

# Prefer AerSimulator if available
try:
    from qiskit_aer import AerSimulator
    use_aer_simulator = True
except ImportError:
    from qiskit import Aer
    use_aer_simulator = False


def apply_measurement(circ: QuantumCircuit) -> QuantumCircuit:
    qc = circ.copy()
    c = ClassicalRegister(qc.num_qubits, "c")
    qc.add_register(c)
    qc.barrier(range(qc.num_qubits))
    qc.measure(range(qc.num_qubits), c)
    return qc


qr = QuantumRegister(4, "q")
circ = QuantumCircuit(qr)

for i in range(4):
    for j in range(i + 1, 4):
        circ.cx(i, j)

qc = apply_measurement(circ)
circuits = [qc.copy() for _ in range(3)]
num_shots = int(1e6)

backend_options_1 = {
    "method": "automatic",
    "max_parallel_threads": 1,
    "max_parallel_experiments": 1,
    "max_parallel_shots": 1,
}

backend_options_2 = {
    "method": "automatic",
    "max_parallel_threads": 1,
    "max_parallel_experiments": 3,
    "max_parallel_shots": 1,
}

if use_aer_simulator:
    backend = AerSimulator()
    backend.set_options(**backend_options_1)
    result1 = backend.run(circuits, shots=num_shots).result()
    print(result1)

    backend = AerSimulator()
    backend.set_options(**backend_options_2)
    result2 = backend.run(circuits, shots=num_shots).result()
    print(result2)
else:
    backend = Aer.get_backend("qasm_simulator")
    backend.set_options(**backend_options_1)
    result1 = backend.run(circuits, shots=num_shots).result()
    print(result1)

    backend = Aer.get_backend("qasm_simulator")
    backend.set_options(**backend_options_2)
    result2 = backend.run(circuits, shots=num_shots).result()
    print(result2)