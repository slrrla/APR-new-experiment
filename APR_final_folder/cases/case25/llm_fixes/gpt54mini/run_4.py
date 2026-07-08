from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
from qiskit.quantum_info import Statevector

bit = 3
bit_lst = list(range(bit))

# Circuit without measurement
qc = QuantumCircuit(bit, bit)
qc.reset(0)
qc.reset(1)
qc.reset(2)
qc.x(0)
qc.x(1)
qc.ccx(0, 1, 2)
qc.barrier()

statevector = Statevector.from_instruction(qc.remove_final_measurements(inplace=False))
print(statevector)

# Measured version
qc_meas = qc.copy()
qc_meas.measure(bit_lst, bit_lst)

sim = AerSimulator()
counts1 = sim.run(qc_meas, shots=1024).result().get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts1}', file=f)

plot_histogram(counts1)
