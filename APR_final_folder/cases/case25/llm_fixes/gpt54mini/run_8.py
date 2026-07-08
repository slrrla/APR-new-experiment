from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))

# Build the quantum part only
qc = QuantumCircuit(bit)
qc.reset(0)
qc.reset(1)
qc.reset(2)
qc.x(0)
qc.x(1)
qc.ccx(0, 1, 2)

# Statevector from the unmeasured circuit
statevector = Statevector.from_instruction(qc)
print(statevector)

# Add measurements only for sampling
qc_meas = qc.copy()
qc_meas.add_register(qc_meas.cregs[0] if qc_meas.cregs else None)
qc_meas = QuantumCircuit(bit, bit)
qc_meas.reset(0)
qc_meas.reset(1)
qc_meas.reset(2)
qc_meas.x(0)
qc_meas.x(1)
qc_meas.ccx(0, 1, 2)
qc_meas.barrier()
qc_meas.measure(bit_lst, bit_lst)

# Run counts simulation
sim = AerSimulator()
result = sim.run(qc_meas, shots=1024).result()
counts1 = result.get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])


from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_histogram

bit = 3
bit_lst = list(range(bit))

# Unmeasured circuit for statevector
qc = QuantumCircuit(bit)
qc.reset(0)
qc.reset(1)
qc.reset(2)
qc.x(0)
qc.x(1)
qc.ccx(0, 1, 2)

statevector = Statevector.from_instruction(qc)
print(statevector)

# Measured circuit for counts
qc_meas = QuantumCircuit(bit, bit)
qc_meas.reset(0)
qc_meas.reset(1)
qc_meas.reset(2)
qc_meas.x(0)
qc_meas.x(1)
qc_meas.ccx(0, 1, 2)
qc_meas.barrier()
qc_meas.measure(bit_lst, bit_lst)

sim = AerSimulator()
counts1 = sim.run(qc_meas, shots=1024).result().get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])