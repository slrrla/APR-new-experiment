
from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

qc = QuantumCircuit(2)
qc.save_statevector(label='initial')      # Save initial state
qc.h(0)
qc.save_statevector(label='after_h')      # Save after Hadamard
qc.cx(0, 1)
qc.save_statevector(label='final')        # Save final state

sim = AerSimulator()
job = sim.run(qc, shots=1)                # run via AerSimulator
result = job.result()

# Snapshots are stored under result.data()['snapshots']['statevector']
snapshots = result.data()['snapshots']['statevector']
initial_sv = snapshots['initial'][0]
after_h_sv = snapshots['after_h'][0]
final_sv = snapshots['final'][0]

# now initial_sv, after_h_sv, final_sv are NumPy arrays containing the saved statevectors
