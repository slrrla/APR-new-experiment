
from qiskit import QuantumCircuit, assemble, Aer
from qiskit.tools.visualization import plot_histogram

num_qubits = 3

# circuit for statevector (no measurements)
qc_sv = QuantumCircuit(num_qubits)
qc_sv.x(0)
qc_sv.x(1)
qc_sv.ccx(0,1,2)

# circuit for sampling (with measurements)
qc_qasm = QuantumCircuit(num_qubits, num_qubits)
qc_qasm.x(0)
qc_qasm.x(1)
qc_qasm.ccx(0,1,2)
qc_qasm.barrier()
qc_qasm.measure(list(range(num_qubits)), list(range(num_qubits)))

# Statevector simulator (run the circuit without measurements)
backend_sv = Aer.get_backend('statevector_simulator')
job_sv = backend_sv.run(assemble(qc_sv))
statevector = job_sv.result().get_statevector()
print("Statevector:", statevector)

# QASM simulator (run the measured circuit)
backend_qasm = Aer.get_backend('qasm_simulator')
job_qasm = backend_qasm.run(assemble(qc_qasm, shots=1024))
counts = job_qasm.result().get_counts()
print("Counts:", counts)

with open('result.txt', 'a') as f:
    print(f'{counts} - {statevector}', file=f)

plot_histogram(counts)
