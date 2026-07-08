from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))

# Build circuit without measurement for statevector
circuit_sv = QuantumCircuit(bit)
circuit_sv.reset(0)
circuit_sv.reset(1)
circuit_sv.reset(2)
circuit_sv.x(0)
circuit_sv.x(1)
circuit_sv.ccx(0, 1, 2)

# Statevector simulation
backend_sv = Aer.get_backend('statevector_simulator')
statevector = backend_sv.run(circuit_sv).result().get_statevector()
print(statevector)

# Build measured circuit for counts
circuit_meas = QuantumCircuit(bit, bit)
circuit_meas.reset(0)
circuit_meas.reset(1)
circuit_meas.reset(2)
circuit_meas.x(0)
circuit_meas.x(1)
circuit_meas.ccx(0, 1, 2)
circuit_meas.barrier()
circuit_meas.measure(bit_lst, bit_lst)

backend_qasm = Aer.get_backend('qasm_simulator')
counts1 = backend_qasm.run(circuit_meas).result().get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'111 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])
