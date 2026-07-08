from qiskit import QuantumCircuit, transpile
from qiskit.visualization import plot_histogram

# Use this import if Aer is installed as a separate package
from qiskit_aer import Aer

bit = 3
bit_lst = list(range(bit))

# Circuit for statevector simulation: no measurements
circuit_sv = QuantumCircuit(bit)
circuit_sv.x(0)
circuit_sv.x(1)
circuit_sv.ccx(0, 1, 2)

backend_sv = Aer.get_backend('statevector_simulator')
tcirc_sv = transpile(circuit_sv, backend_sv)
result_sv = backend_sv.run(tcirc_sv).result()
statevector = result_sv.get_statevector()
print(statevector)

# Circuit for counts: add measurements
circuit_counts = QuantumCircuit(bit, bit)
circuit_counts.x(0)
circuit_counts.x(1)
circuit_counts.ccx(0, 1, 2)
circuit_counts.barrier()
circuit_counts.measure(bit_lst, bit_lst)

backend_qasm = Aer.get_backend('qasm_simulator')
tcirc_counts = transpile(circuit_counts, backend_qasm)
result_counts = backend_qasm.run(tcirc_counts, shots=1024).result()
counts1 = result_counts.get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'111 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])
