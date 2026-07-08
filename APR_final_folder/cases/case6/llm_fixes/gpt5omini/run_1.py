
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute
from qiskit.circuit.library import XGate

# create registers and circuit
qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, "cr")
qc = QuantumCircuit(qr, cr)

# put four control qubits (8..11) into superposition
for i in range(8, 12):
    qc.h(qr[i])

# create a 4-controlled X gate; use integer ctrl_state for compatibility
# first argument is number of control qubits (4)
ctrl_state_int = 0b1111  # or 15
ctrl_x = XGate().control(4, ctrl_state=ctrl_state_int)

# append the gate using explicit qubit objects (controls first, then target)
qc.append(ctrl_x, [qr[8], qr[9], qr[10], qr[11], qr[4]])

qc.barrier()

# measure all qubits into corresponding classical bits
for i in range(36):
    qc.measure(qr[i], cr[i])

# run on Aer qasm simulator (make sure qiskit-aer is installed)
backend_sim = Aer.get_backend('qasm_simulator')  # or 'aer_simulator' in newer Aer versions
job_sim = execute(qc, backend_sim, shots=1024)
result_sim = job_sim.result()
counts = result_sim.get_counts(qc)
print(list(counts.keys()))
