from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))

# Build the quantum part of the circuit
qc = QuantumCircuit(bit)
qc.x(0)
qc.x(1)
qc.ccx(0, 1, 2)

# Statevector from the unitary/quantum part only
sv_backend = Aer.get_backend('statevector_simulator')
statevector = sv_backend.run(qc).result().get_statevector()
print(statevector)

# Add measurements only for sampling
qc_meas = qc.copy()
qc_meas.add_register(qc.cregs[0] if qc.cregs else None)  # not needed; kept for clarity
qc_meas = QuantumCircuit(bit, bit)
qc_meas.x(0)
qc_meas.x(1)
qc_meas.ccx(0, 1, 2)
qc_meas.barrier()
qc_meas.measure(bit_lst, bit_lst)

qasm_backend = Aer.get_backend('qasm_simulator')
counts1 = qasm_backend.run(qc_meas).result().get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])


from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram

# Quantum circuit without measurements
qc = QuantumCircuit(3)
qc.x(0)
qc.x(1)
qc.ccx(0, 1, 2)

sv_backend = Aer.get_backend('statevector_simulator')
statevector = sv_backend.run(qc).result().get_statevector()
print(statevector)

# Measured circuit for counts
qc_meas = QuantumCircuit(3, 3)
qc_meas.x(0)
qc_meas.x(1)
qc_meas.ccx(0, 1, 2)
qc_meas.barrier()
qc_meas.measure([0, 1, 2], [0, 1, 2])

qasm_backend = Aer.get_backend('qasm_simulator')
counts1 = qasm_backend.run(qc_meas).result().get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])