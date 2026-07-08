
from qiskit import QuantumCircuit, Aer, assemble
from qiskit.visualization import plot_histogram

bits = 3

# Circuit for statevector (no measurements)
circ_sv = QuantumCircuit(bits)
circ_sv.reset(0); circ_sv.reset(1); circ_sv.reset(2)
circ_sv.x(0)
circ_sv.x(1)
circ_sv.ccx(0, 1, 2)

# Circuit for QASM/counts (with measurements)
circ_qasm = QuantumCircuit(bits, bits)
circ_qasm.reset(0); circ_qasm.reset(1); circ_qasm.reset(2)
circ_qasm.x(0)
circ_qasm.x(1)
circ_qasm.ccx(0, 1, 2)
circ_qasm.barrier()
circ_qasm.measure(list(range(bits)), list(range(bits)))

# Get statevector from circuit without measurements
backend_sv = Aer.get_backend('statevector_simulator')
job_sv = backend_sv.run(assemble(circ_sv))
statevector = job_sv.result().get_statevector()
print(statevector)

# Get counts from qasm simulator (with measurements)
backend_qasm = Aer.get_backend('qasm_simulator')
job_qasm = backend_qasm.run(assemble(circ_qasm))
counts = job_qasm.result().get_counts()
print(counts)

with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts}', file=f)

plot_histogram([counts], legend=['Simulator'])
