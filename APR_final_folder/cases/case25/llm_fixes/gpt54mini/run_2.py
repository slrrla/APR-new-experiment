from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))

# Circuit for statevector simulation: no measurements
qc_sv = QuantumCircuit(bit)
qc_sv.x(0)
qc_sv.x(1)
qc_sv.ccx(0, 1, 2)

# Circuit for shot-based simulation: include measurements
qc_qasm = QuantumCircuit(bit, bit)
qc_qasm.x(0)
qc_qasm.x(1)
qc_qasm.ccx(0, 1, 2)
qc_qasm.barrier()
qc_qasm.measure(bit_lst, bit_lst)

# Statevector
sv_sim = AerSimulator(method="statevector")
qc_sv_t = transpile(qc_sv, sv_sim)
result_sv = sv_sim.run(qc_sv_t).result()
statevector = result_sv.get_statevector(qc_sv_t)
print(statevector)

# Counts
qasm_sim = AerSimulator()
qc_qasm_t = transpile(qc_qasm, qasm_sim)
result_qasm = qasm_sim.run(qc_qasm_t, shots=1024).result()
counts1 = result_qasm.get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])
