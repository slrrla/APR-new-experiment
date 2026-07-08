
from qiskit import QuantumCircuit, Aer, transpile
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_histogram

# circuit size
n = 3
qubit_indices = list(range(n))

# 1) Build unitary-only circuit (no classical bits / no measurements)
unitary_qc = QuantumCircuit(n)   # qubits only
# initial state is |000>, no need to reset
unitary_qc.x(0)
unitary_qc.x(1)
unitary_qc.ccx(0, 1, 2)

# get statevector (backend-agnostic)
statevector = Statevector.from_instruction(unitary_qc)
print("Statevector:", statevector)           # shows amplitudes

# 2) Build measurement circuit to get counts
meas_qc = QuantumCircuit(n, n)
meas_qc.x(0)
meas_qc.x(1)
meas_qc.ccx(0, 1, 2)
meas_qc.barrier()
meas_qc.measure(qubit_indices, qubit_indices)

# run qasm-like simulator for counts
backend = Aer.get_backend('aer_simulator')   # modern Aer backend
tqc = transpile(meas_qc, backend)
result = backend.run(tqc, shots=1024).result()
counts = result.get_counts()
print("Counts:", counts)

# Persist result
with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts}', file=f)

# histogram
plot_histogram(counts, legend=['Simulator'])
