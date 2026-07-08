
from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

# build circuit and label saves
qc = QuantumCircuit(2)
qc.save_statevector(label='init')        # initial state
qc.h(0)
qc.save_statevector(label='after_h')     # after Hadamard
qc.cx(0, 1)
qc.save_statevector(label='final')       # after CNOT

# run with AerSimulator
sim = AerSimulator()
result = sim.run(qc).result()

# Extract saved statevectors from snapshots (index 0 is the single shot of statevector)
data = result.data(0)
sv_init   = data['snapshots']['statevector']['init'][0]
sv_after_h= data['snapshots']['statevector']['after_h'][0]
sv_final  = data['snapshots']['statevector']['final'][0]

# sv_init, sv_after_h, sv_final are numpy arrays containing the complex amplitudes
