
from qiskit import QuantumCircuit, Aer, transpile
from qiskit.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))

# build gate-only circuit
gate_circ = QuantumCircuit(bit, bit)
gate_circ.reset(0); gate_circ.reset(1); gate_circ.reset(2)
gate_circ.x(0); gate_circ.x(1)
gate_circ.ccx(0, 1, 2)

# copy the gate circuit for statevector simulation (no measurements)
circ_sv = gate_circ.copy()

# prepare circuit for qasm (with measurements)
circ_qasm = gate_circ.copy()
circ_qasm.barrier()
circ_qasm.measure(bit_lst, bit_lst)

# Statevector simulation (run circuit without measurements)
backend_sv = Aer.get_backend('statevector_simulator')  # or 'aer_simulator' with method='statevector' on newer Aer
t_sv = transpile(circ_sv, backend_sv)
job_sv = backend_sv.run(t_sv)
statevector = job_sv.result().get_statevector()
print('statevector:', statevector)

# QASM simulation (counts)
backend_qasm = Aer.get_backend('qasm_simulator')  # or 'aer_simulator' on newer Aer
t_qasm = transpile(circ_qasm, backend_qasm)
job_qasm = backend_qasm.run(t_qasm, shots=1024)
counts = job_qasm.result().get_counts()
print('counts:', counts)

# Save results
with open('result.txt', 'a') as f:
    print(f'{counts} - {statevector}', file=f)

# plot histogram
plot_histogram(counts, legend=['Simulator'])
