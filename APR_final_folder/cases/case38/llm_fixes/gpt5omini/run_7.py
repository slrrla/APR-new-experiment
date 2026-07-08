
from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

qc = QuantumCircuit(2)
qc.save_statevector(label='sv_init')   # Save initial state with label
qc.h(0)
qc.save_statevector(label='sv_after_h')# Save after Hadamard with label
qc.cx(0, 1)
qc.save_statevector(label='sv_after_cx')# Save after CNOT with label

sim = AerSimulator()
tqc = transpile(qc, sim)
job = sim.run(tqc)
result = job.result()

# Extract saved statevectors from the snapshots
data = result.data()
snapshots = data['snapshots']['statevector']
sv_init = snapshots['sv_init'][0]       # numpy array for initial statevector
sv_after_h = snapshots['sv_after_h'][0]
sv_after_cx = snapshots['sv_after_cx'][0]

print("initial:", sv_init)
print("after H:", sv_after_h)
print("after CX:", sv_after_cx)
