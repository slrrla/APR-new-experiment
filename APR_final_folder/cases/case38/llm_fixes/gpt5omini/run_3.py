
from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

# build circuit and label each saved state
qc = QuantumCircuit(2)
qc.save_statevector(label='init_state')
qc.h(0)
qc.save_statevector(label='after_h')
qc.cx(0, 1)
qc.save_statevector(label='after_cx')

# run on AerSimulator
sim = AerSimulator()
tqc = transpile(qc, sim)
job = sim.run(tqc)        # or sim.run(tqc, shots=1)
result = job.result()

# retrieve saved snapshots (statevectors)
snapshots = result.data().get('snapshots', {}).get('statevector', {})

init_sv = snapshots['init_state']['value'][0]
after_h_sv = snapshots['after_h']['value'][0]
after_cx_sv = snapshots['after_cx']['value'][0]

# final statevector (convenience)
final_sv = result.get_statevector(tqc)

# Now init_sv, after_h_sv, after_cx_sv contain the three saved statevectors.
