
from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

# build circuit and add labeled saves
q1 = QuantumCircuit(2)
q1.save_statevector(label='sv0')   # initial state
q1.h(0)
q1.save_statevector(label='sv1')   # after H
q1.cx(0, 1)
q1.save_statevector(label='sv2')   # after CNOT

# set up simulator and run
sim = AerSimulator()
tq = transpile(q1, sim)
job = sim.run(tq, shots=1)   # use shots=1 so each snapshot has one entry
result = job.result()

# extract snapshot statevectors
snapshots = result.data(0)['snapshots']['statevector']
sv0 = snapshots['sv0'][0]  # first (and only) shot
sv1 = snapshots['sv1'][0]
sv2 = snapshots['sv2'][0]

print("sv0:", sv0)
print("sv1:", sv1)
print("sv2:", sv2)
