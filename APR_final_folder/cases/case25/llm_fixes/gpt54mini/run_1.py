from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram

# Quantum part
qc = QuantumCircuit(3, 3)
qc.x(0)
qc.x(1)
qc.ccx(0, 1, 2)

# Statevector simulation: no measurements
sv_backend = Aer.get_backend('statevector_simulator')
sv_circuit = qc.copy()
sv_circuit.save_statevector()
sv_result = sv_backend.run(transpile(sv_circuit, sv_backend)).result()
statevector = sv_result.get_statevector()

print(statevector)

# QASM simulation: with measurements
measure_circuit = qc.copy()
measure_circuit.measure([0, 1, 2], [0, 1, 2])

qasm_backend = Aer.get_backend('qasm_simulator')
compiled = transpile(measure_circuit, qasm_backend)
counts1 = qasm_backend.run(compiled, shots=1024).result().get_counts()

print(counts1)

with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])
