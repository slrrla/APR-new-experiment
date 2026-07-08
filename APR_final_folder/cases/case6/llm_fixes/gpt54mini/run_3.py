from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit.circuit.library import XGate
from qiskit_aer import AerSimulator
from qiskit import transpile

qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, "cr")
qc = QuantumCircuit(qr, cr)

# Put the control qubits into superposition
for i in range(8, 12):
    qc.h(i)

# 4-control X gate with controls on qubits 8,9,10,11 and target on qubit 4
gate = XGate().control(4, ctrl_state='1111')
qc.append(gate, [8, 9, 10, 11, 4])

qc.barrier()

# Measure all qubits
qc.measure(qr, cr)

# Simulate
backend_sim = AerSimulator()
tqc = transpile(qc, backend_sim)
job_sim = backend_sim.run(tqc, shots=1024)
result_sim = job_sim.result()
counts = result_sim.get_counts()

print(list(counts.keys()))
