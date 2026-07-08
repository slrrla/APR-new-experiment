from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))

# Circuit for statevector (no measurements)
qc_sv = QuantumCircuit(bit)
qc_sv.x(0)
qc_sv.x(1)
qc_sv.ccx(0, 1, 2)

backend_sv = Aer.get_backend('statevector_simulator')
statevector = backend_sv.run(qc_sv).result().get_statevector()
print(statevector)

# Circuit for counts (with measurements)
qc_qasm = QuantumCircuit(bit, bit)
qc_qasm.x(0)
qc_qasm.x(1)
qc_qasm.ccx(0, 1, 2)
qc_qasm.barrier()
qc_qasm.measure(bit_lst, bit_lst)

backend_qasm = Aer.get_backend('qasm_simulator')
counts1 = backend_qasm.run(qc_qasm).result().get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'111 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])