from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
from qiskit.quantum_info import Statevector

bit = 3
bit_lst = list(range(bit))

# Build the quantum part of the circuit
qc = QuantumCircuit(bit, bit)
qc.x(0)
qc.x(1)
qc.ccx(0, 1, 2)

# Statevector must be taken before measurement
statevector = Statevector.from_instruction(qc)
print(statevector)

# Add measurements only for sampling/counts
meas_circuit = qc.copy()
meas_circuit.barrier()
meas_circuit.measure(bit_lst, bit_lst)

sim = AerSimulator()

# Run counts
result = sim.run(meas_circuit, shots=1024).result()
counts1 = result.get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts1}', file=f)

plot_histogram(counts1)
