from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))

# Circuit for statevector (no measurement)
circuit_sv = QuantumCircuit(bit)
circuit_sv.reset(0)
circuit_sv.reset(1)
circuit_sv.reset(2)
circuit_sv.x(0)
circuit_sv.x(1)
circuit_sv.ccx(0, 1, 2)

backend_sv = Aer.get_backend('statevector_simulator')
statevector = backend_sv.run(circuit_sv).result().get_statevector()
print(statevector)

# Circuit for counts (with measurement)
circuit_qasm = QuantumCircuit(bit, bit)
circuit_qasm.reset(0)
circuit_qasm.reset(1)
circuit_qasm.reset(2)
circuit_qasm.x(0)
circuit_qasm.x(1)
circuit_qasm.ccx(0, 1, 2)
circuit_qasm.barrier()
circuit_qasm.measure(bit_lst, bit_lst)

backend_qasm = Aer.get_backend('qasm_simulator')
counts1 = backend_qasm.run(circuit_qasm).result().get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])
