from qiskit import QuantumCircuit
from qiskit.visualization import plot_histogram
from qiskit_aer import Aer

bit = 3
bit_lst = list(range(bit))

# Circuit for statevector (no measurement)
sv_circuit = QuantumCircuit(bit)
sv_circuit.reset(0)
sv_circuit.reset(1)
sv_circuit.reset(2)
sv_circuit.x(0)
sv_circuit.x(1)
sv_circuit.ccx(0, 1, 2)
sv_circuit.barrier()

# Get statevector
sv_backend = Aer.get_backend('statevector_simulator')
sv_result = sv_backend.run(sv_circuit).result()
statevector = sv_result.get_statevector()
print(statevector)

# Separate circuit for counts (with measurement)
qasm_circuit = QuantumCircuit(bit, bit)
qasm_circuit.reset(0)
qasm_circuit.reset(1)
qasm_circuit.reset(2)
qasm_circuit.x(0)
qasm_circuit.x(1)
qasm_circuit.ccx(0, 1, 2)
qasm_circuit.barrier()
qasm_circuit.measure(bit_lst, bit_lst)

qasm_backend = Aer.get_backend('qasm_simulator')
qasm_result = qasm_backend.run(qasm_circuit, shots=1024).result()
counts1 = qasm_result.get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'{statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])