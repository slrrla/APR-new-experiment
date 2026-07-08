
from qiskit import transpile, QuantumCircuit
from qiskit.providers.aer import AerSimulator

# build circuit and give each save a unique label
qc = QuantumCircuit(2)
qc.save_statevector(label='init')
qc.h(0)
qc.save_statevector(label='after_h')
qc.cx(0, 1)
qc.save_statevector(label='after_cx')

# run on AerSimulator
sim = AerSimulator()
tqc = transpile(qc, sim)
result = sim.run(tqc).result()

# access saved statevectors (snapshots) by label
snapshots = result.data()['snapshots']['statevector']
sv_init = snapshots['init'][0]
sv_after_h = snapshots['after_h'][0]
sv_after_cx = snapshots['after_cx'][0]

# sv_init, sv_after_h, sv_after_cx are numpy arrays representing the statevectors
