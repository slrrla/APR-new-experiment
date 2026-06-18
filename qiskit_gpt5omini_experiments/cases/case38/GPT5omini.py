from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator
import numpy as np

# build circuit and save intermediate statevectors
qc = QuantumCircuit(2)
qc.save_statevector()    # initial state
qc.h(0)
qc.save_statevector()    # after H on qubit 0
qc.cx(0, 1)
qc.save_statevector()    # after CNOT

# simulate
sim = AerSimulator()
tqc = transpile(qc, sim)
job = sim.run(tqc, shots=1)
result = job.result()

# retrieve saved statevectors from result snapshots
# result.data(0)['snapshots']['statevector']['statevector'] is a list of arrays (one per save_statevector call)
snapshots = result.data(0)['snapshots']['statevector']['statevector']
statevectors = [np.array(sv) for sv in snapshots]  # convert to numpy arrays if needed

# statevectors now contains the three saved statevectors in order
