
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute
from qiskit.circuit.library import XGate

qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, 'cr')
qc = QuantumCircuit(qr, cr)

# apply Hadamards on qubits 8..11
for i in range(8, 12):
    qc.h(qr[i])

# build a 4-controlled X (controls then target)
gate = XGate().control(num_ctrl_qubits=4, ctrl_state='1111')
# pass actual Qubit objects in the order [ctrl0, ctrl1, ctrl2, ctrl3, target]
qc.append(gate, [qr[8], qr[9], qr[10], qr[11], qr[4]])

qc.barrier()

# measure all qubits to classical bits
qc.measure(qr, cr)

# simulate
backend_sim = Aer.get_backend('qasm_simulator')
job_sim = execute(qc, backend_sim, shots=1024)
result_sim = job_sim.result()
counts = result_sim.get_counts(qc)

# print the measured bitstrings (keys of counts)
res = list(counts.keys())
print(res)
