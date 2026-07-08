
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute, Aer
from qiskit.circuit.library import XGate

qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, "cr")
qc = QuantumCircuit(qr, cr)

# put H on qubits 8..11
for i in range(8, 12):
    qc.h(qr[i])

# create a 4-control X (mcx) with control state '1111'
gate = XGate().control(num_ctrl_qubits=4, ctrl_state='1111')

# append with explicit qubit objects: controls first, then target
qc.append(gate, [qr[8], qr[9], qr[10], qr[11], qr[4]])

qc.barrier()

# measure all qubits
qc.measure(qr, cr)

# draw (returns a matplotlib Figure for output='mpl')
# fig = qc.draw(output='mpl')
# fig.savefig('out.png')   # uncomment to save

backend_sim = Aer.get_backend('qasm_simulator')
job_sim = execute(qc, backend_sim, shots=1024)
result_sim = job_sim.result()
counts = result_sim.get_counts(qc)

# collect and print result keys
res = list(counts.keys())
print(res)
