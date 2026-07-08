from qiskit import QuantumCircuit
from qiskit.circuit import QuantumRegister, ClassicalRegister
from qiskit_aer import Aer
from qiskit import transpile

def apply_measurement(circ):
    c = ClassicalRegister(circ.num_qubits, 'c')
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
circuits = [qc.copy() for _ in range(3)]
num_shots = int(1e6)

backend = Aer.get_backend('qasm_simulator')
backend.set_options(
    method='automatic',
    max_parallel_threads=1,
    max_parallel_experiments=1,
    max_parallel_shots=1
)

t_circuits = transpile(circuits, backend)
result = backend.run(t_circuits, shots=num_shots).result()
print(result)

backend.set_options(
    method='automatic',
    max_parallel_threads=1,
    max_parallel_experiments=3,
    max_parallel_shots=1
)

t_circuits = transpile(circuits, backend)
result = backend.run(t_circuits, shots=num_shots).result()
print(result)
