
from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

# Build circuit and label saves
qc = QuantumCircuit(2)
qc.save_statevector(label='initial')
qc.h(0)
qc.save_statevector(label='after_h')
qc.cx(0, 1)
qc.save_statevector(label='after_cx')

# Run on AerSimulator
sim = AerSimulator()
job = sim.run(qc)           # or: sim.run(transpile(qc, sim))
result = job.result()

# Extract snapshots: Aer stores saved statevectors under result.data()['snapshots']['statevector']
snapshots = result.data().get('snapshots', {}).get('statevector', {})

initial_sv = snapshots['initial'][0]
after_h_sv = snapshots['after_h'][0]
after_cx_sv = snapshots['after_cx'][0]

# now initial_sv, after_h_sv, after_cx_sv are numpy arrays (statevectors)
