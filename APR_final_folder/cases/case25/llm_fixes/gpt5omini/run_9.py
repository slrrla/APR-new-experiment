
from qiskit import QuantumCircuit, assemble, Aer
from qiskit.visualization import plot_histogram

bit = 3
# Build circuit with measurements (for counts)
circuit = QuantumCircuit(bit, bit)
circuit.reset(range(bit))
circuit.x(0)
circuit.x(1)
circuit.ccx(0, 1, 2)
circuit.barrier()
circuit.measure(range(bit), range(bit))

# Build a copy WITHOUT measurements to get the pure statevector
circuit_sv = QuantumCircuit(bit)
circuit_sv.reset(range(bit))
circuit_sv.x(0)
circuit_sv.x(1)
circuit_sv.ccx(0, 1, 2)
# no measure on circuit_sv

# Statevector simulation (use the circuit without measurements)
backend_sv = Aer.get_backend('statevector_simulator')
job_sv = backend_sv.run(assemble(circuit_sv))
statevector = job_sv.result().get_statevector()
print("Statevector:", statevector)

# QASM simulation for measurement counts (use the circuit with measurements)
backend_qasm = Aer.get_backend('qasm_simulator')
job_qasm = backend_qasm.run(assemble(circuit, shots=1024))
counts = job_qasm.result().get_counts()
print("Counts:", counts)

# Write measured result and statevector to file (use actual measured key)
most_likely = max(counts, key=counts.get)
with open('result.txt', 'a') as f:
    f.write(f'{most_likely} - {statevector} - {counts}\n')

plot_histogram(counts, legend=['Simulator'])
