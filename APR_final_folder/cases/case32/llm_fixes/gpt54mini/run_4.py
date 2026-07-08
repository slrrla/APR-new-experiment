from qiskit import QuantumCircuit, transpile
from qiskit.circuit import QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator

def apply_measurement(circ):
    c = ClassicalRegister(len(circ.qubits), 'c')
    meas = QuantumCircuit(circ.qregs[0], c)
    meas.barrier()
    meas.measure(circ.qubits, c)
    return circ.compose(meas)

qr = QuantumRegister(4, 'q')
circ = QuantumCircuit(qr)

for i in range(4):
    for j in range(i + 1, 4):
        circ.cx(i, j)

qc = apply_measurement(circ)

# Make independent copies of the circuit
circuits = [qc.copy() for _ in range(3)]

num_shots = int(1e6)
backend = AerSimulator(method='automatic')

backend_options = {
    'max_parallel_threads': 1,
    'max_parallel_experiments': 1,
    'max_parallel_shots': 1
}

transpiled_circuits = transpile(circuits, backend)
result = backend.run(
    transpiled_circuits,
    shots=num_shots,
    **backend_options
).result()

print(result)

backend_options = {
    'max_parallel_threads': 1,
    'max_parallel_experiments': 3,
    'max_parallel_shots': 1
}

result = backend.run(
    transpile(circuits, backend),
    shots=num_shots,
    **backend_options
).result()

print(result)
