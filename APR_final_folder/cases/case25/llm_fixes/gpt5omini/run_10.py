
from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

bit = 3
qc = QuantumCircuit(bit, bit)
qc.reset(range(bit))
qc.x(0)
qc.x(1)
qc.ccx(0,1,2)

sim = AerSimulator()

# 1) Get statevector: use a copy without measurement and request save_statevector
qc_sv = qc.copy()
qc_sv.save_statevector()               # instruct simulator to save the statevector
qc_sv = transpile(qc_sv, sim)
result_sv = sim.run(qc_sv).result()
statevector = result_sv.data(0)['statevector']
print(statevector)

# 2) Get counts: measure and run shot-based simulation
qc_meas = qc.copy()
qc_meas.measure(range(bit), range(bit))
qc_meas = transpile(qc_meas, sim)
result_qasm = sim.run(qc_meas, shots=1024).result()
counts = result_qasm.get_counts()
print(counts)

# (optional) write to file / plot histogram as before
with open('result.txt', 'a') as f:
    print(f'011 - {statevector} - {counts}', file=f)
