from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute
from qiskit.circuit.library import XGate

qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, "cr")
qc = QuantumCircuit(qr, cr)

# Put qubits 8..11 into superposition
for i in range(8, 12):
    qc.h(qr[i])

# build a 4-control X (controls: 8,9,10,11; target: 4)
gate = XGate().control(num_ctrl_qubits=4, ctrl_state='1111')
qargs = [qr[8], qr[9], qr[10], qr[11], qr[4]]
qc.append(gate, qargs)

qc.barrier()

# measure into classical bits (use register bits)
for i in range(36):
    qc.measure(qr[i], cr[i])

# run on Aer qasm simulator
backend_sim = Aer.get_backend('qasm_simulator')
job_sim = execute(qc, backend_sim, shots=1024)
result_sim = job_sim.result()
counts = result_sim.get_counts()  # no need to pass qc here
print(list(counts.keys()))
