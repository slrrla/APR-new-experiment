from qiskit import QuantumCircuit
from qiskit.visualization import plot_histogram

# Use this import for current Aer installations
from qiskit_aer import Aer
from qiskit.quantum_info import Statevector

bit = 3
bit_lst = list(range(bit))

# Build circuit without measurement first
circuit = QuantumCircuit(bit, bit)
circuit.reset(0)
circuit.reset(1)
circuit.reset(2)
circuit.x(0)
circuit.x(1)
circuit.ccx(0, 1, 2)
circuit.barrier()

# Get statevector before measurement
statevector = Statevector.from_instruction(circuit)
print(statevector)

# Create a measured copy for counts
meas_circuit = circuit.copy()
meas_circuit.measure(bit_lst, bit_lst)

backend = Aer.get_backend('qasm_simulator')
job = backend.run(meas_circuit, shots=1024)
counts1 = job.result().get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'111 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])
