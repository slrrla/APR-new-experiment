
from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

# build circuit and save labelled statevectors
qc = QuantumCircuit(2)
qc.save_statevector(label='init')          # initial state
qc.h(0)
qc.save_statevector(label='after_h')      # after H
qc.cx(0, 1)
qc.save_statevector(label='after_cx')     # after CNOT (final)

# simulate with AerSimulator
sim = AerSimulator()
job = sim.run(qc)    # shots not needed for statevector snapshots
result = job.result()

# access saved snapshots (statevectors are under 'snapshots' -> 'statevector')
snapshots = result.results[0].data['snapshots']['statevector']
state_init = snapshots['init'][0]         # array for initial state
state_after_h = snapshots['after_h'][0]   # array after H
state_after_cx = snapshots['after_cx'][0] # array after CNOT

# now state_init, state_after_h, state_after_cx are the NumPy statevectors
