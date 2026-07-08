
from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

qc = QuantumCircuit(2)
qc.save_statevector(label='init')        # label the snapshot
qc.h(0)
qc.save_statevector(label='after_h')     # another labeled snapshot
qc.cx(0, 1)
qc.save_statevector(label='after_cx')    # final labeled snapshot

sim = AerSimulator()
job = sim.run(qc)            # use AerSimulator.run (preferred over execute)
result = job.result()

# Extract saved statevectors from the snapshots dictionary:
snapshots = result.results[0].data['snapshots']['statevector']
state_init = snapshots['init'][0]['value']
state_after_h = snapshots['after_h'][0]['value']
state_after_cx = snapshots['after_cx'][0]['value']

# state_init, state_after_h, state_after_cx are numpy arrays with the saved statevectors
