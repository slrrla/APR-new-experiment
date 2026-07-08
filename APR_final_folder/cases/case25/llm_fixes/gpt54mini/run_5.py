from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))

# Build the quantum circuit without measurement first
qc = QuantumCircuit(bit, bit)
qc.x(0)
qc.x(1)
qc.ccx(0, 1, 2)

# Get the statevector before measurement
statevector = Statevector.from_instruction(qc)
print(statevector)

# Add measurement only for sampling
qc_measure = qc.copy()
qc_measure.barrier()
qc_measure.measure(bit_lst, bit_lst)

backend = AerSimulator()
compiled = transpile(qc_measure, backend)
result = backend.run(compiled, shots=1024).result()
counts1 = result.get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'111 - {statevector} - {counts1}', file=f)

plot_histogram(counts1)
