from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram

# Build the unitary circuit first (no measurements)
qc = QuantumCircuit(3, 3)
qc.x(0)
qc.x(1)
qc.ccx(0, 1, 2)

# Statevector simulation should use the circuit without measurements
sv_backend = Aer.get_backend('statevector_simulator')
statevector = sv_backend.run(qc).result().get_statevector()
print(statevector)

# Create a separate measured circuit for sampling
qc_meas = qc.copy()
qc_meas.barrier()
qc_meas.measure([0, 1, 2], [0, 1, 2])

qasm_backend = Aer.get_backend('qasm_simulator')
result = qasm_backend.run(qc_meas, shots=1024).result()
counts1 = result.get_counts()
print(counts1)

with open('result.txt', 'a') as f:
    print(f'111 - {statevector} - {counts1}', file=f)

plot_histogram([counts1], legend=['Simulator'])


  result = sv_backend.run(qc).result()
  statevector = result.get_statevector(qc)