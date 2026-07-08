
from qiskit import QuantumCircuit, transpile
from qiskit.visualization import plot_histogram
from qiskit.providers.aer import AerSimulator

bit = 3

# build the circuit (no measurement yet)
qc = QuantumCircuit(bit, bit)
qc.reset(range(bit))
qc.x(0)
qc.x(1)
qc.ccx(0, 1, 2)
qc.barrier()

# 1) Statevector: run a copy without measurements
sv_backend = AerSimulator(method='statevector')
qc_sv = qc.copy()
qc_sv = transpile(qc_sv, sv_backend)
sv_result = sv_backend.run(qc_sv).result()
statevector = sv_result.get_statevector()
print("Statevector:", statevector)

# 2) QASM (counts): run a separate copy with measurement
qc_meas = qc.copy()
qc_meas.measure(range(bit), range(bit))
qasm_backend = AerSimulator()  # default is qasm simulation
qc_meas = transpile(qc_meas, qasm_backend)
qasm_result = qasm_backend.run(qc_meas, shots=1024).result()
counts = qasm_result.get_counts()
print("Counts:", counts)

# optional: write results and plot
with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts}', file=f)

plot_histogram(counts, legend=['Simulator'])
