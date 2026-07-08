circuit.measure(bit_lst, bit_lst)
  

from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))

# Build the quantum circuit
circuit = QuantumCircuit(bit, bit)
circuit.x(0)
circuit.x(1)
circuit.ccx(0, 1, 2)

# Statevector simulation must be done before measurement
sv_circuit = circuit.copy()
statevector_backend = Aer.get_backend('statevector_simulator')
statevector = statevector_backend.run(sv_circuit).result().get_statevector()

print(statevector)

# Add measurements only for sampling
circuit.measure(bit_lst, bit_lst)

qasm_backend = Aer.get_backend('qasm_simulator')
result = qasm_backend.run(circuit, shots=1024).result()
counts1 = result.get_counts()

print(counts1)

with open('result.txt', 'a') as f:
    print(f'111 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])