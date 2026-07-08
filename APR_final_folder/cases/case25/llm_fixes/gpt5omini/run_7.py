
from qiskit import QuantumCircuit, assemble
from qiskit import Aer

# create the gate-only circuit
bit = 3
qc = QuantumCircuit(bit, bit)
qc.reset(0); qc.reset(1); qc.reset(2)
qc.x(0); qc.x(1)
qc.ccx(0, 1, 2)
# do NOT measure here for statevector inspection

# statevector simulation: use circuit without measurements
backend_sv = Aer.get_backend('statevector_simulator')
sv_job = backend_sv.run(assemble(qc))
statevector = sv_job.result().get_statevector()
print("Statevector (pre-measurement):", statevector)

# prepare a separate circuit with measurements for counts
qc_meas = qc.copy()
qc_meas.barrier()
qc_meas.measure(list(range(bit)), list(range(bit)))

backend_qasm = Aer.get_backend('qasm_simulator')
qasm_job = backend_qasm.run(assemble(qc_meas, shots=1024))
counts = qasm_job.result().get_counts()
print("Counts:", counts)

# optionally save results
with open('result.txt', 'a') as f:
    print(f'{counts} - {statevector}', file=f)
