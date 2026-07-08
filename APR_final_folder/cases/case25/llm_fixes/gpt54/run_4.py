from qiskit import QuantumCircuit
from qiskit.visualization import plot_histogram
from qiskit_aer import Aer

bit = 3
bit_lst = list(range(bit))

# Circuit for statevector
sv_circuit = QuantumCircuit(bit)
sv_circuit.reset(0)
sv_circuit.reset(1)
sv_circuit.reset(2)
sv_circuit.x(0)
sv_circuit.x(1)
sv_circuit.ccx(0, 1, 2)

sv_backend = Aer.get_backend('statevector_simulator')
statevector = sv_backend.run(sv_circuit).result().get_statevector()
print(statevector)

# Circuit for measurement/counts
meas_circuit = QuantumCircuit(bit, bit)
meas_circuit.reset(0)
meas_circuit.reset(1)
meas_circuit.reset(2)
meas_circuit.x(0)
meas_circuit.x(1)
meas_circuit.ccx(0, 1, 2)
meas_circuit.barrier()
meas_circuit.measure(bit_lst, bit_lst)

qasm_backend = Aer.get_backend('qasm_simulator')
counts1 = qasm_backend.run(meas_circuit, shots=1024).result().get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'111 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])
