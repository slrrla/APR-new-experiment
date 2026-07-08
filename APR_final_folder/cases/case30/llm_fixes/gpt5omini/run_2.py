
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# Registers
search = QuantumRegister(4, 's')    # search register S0..S3
m = QuantumRegister(1, 'm')         # phase qubit (prepare in |->)
anc = QuantumRegister(3, 'anc')     # ancilla qubits for computing terms
creg = ClassicalRegister(4, 'c')    # result classical register

qc = QuantumCircuit(search, m, anc, creg)

# prepare m in |-> for phase oracle
qc.x(m)
qc.h(m)

# put search qubits into uniform superposition
qc.h(search)

iterations = 2
for _ in range(iterations):

    # --- Oracle compute: anc[1] = S1 & !S2 & S3, anc[2] = S0 & S1 ---
    qc.x(search[2])                                  # invert S2
    qc.ccx(search[1], search[2], anc[0])             # anc0 = S1 & !S2
    qc.ccx(search[3], anc[0], anc[1])                # anc1 = S1 & !S2 & S3
    qc.x(search[2])                                  # restore S2

    qc.ccx(search[0], search[1], anc[2])             # anc2 = S0 & S1

    # --- Oracle phase flip: m ^= (anc1 OR anc2) ---
    qc.cx(anc[1], m[0])
    qc.cx(anc[2], m[0])
    qc.ccx(anc[1], anc[2], m[0])                     # now m ^= anc1 OR anc2

    # --- Uncompute ancillas (reverse of compute) ---
    qc.ccx(search[0], search[1], anc[2])             # uncompute anc2
    qc.x(search[2])
    qc.ccx(search[3], anc[0], anc[1])                # uncompute anc1 (second half)
    qc.ccx(search[1], search[2], anc[0])             # uncompute anc0 (first half)
    qc.x(search[2])

    # --- Diffusion (inversion about the mean) on search register ---
    qc.h(search)
    qc.x(search)
    # Implement multi-controlled Z on |0000> via mcx on first 3 -> last then H on last to convert X<->Z
    qc.h(search[3])
    qc.mcx([search[0], search[1], search[2]], search[3], anc, mode='v-chain')  # uses ancillas
    qc.h(search[3])
    qc.x(search)
    qc.h(search)

# measure search register
qc.measure(search, creg)

# run the circuit
backend_sim = Aer.get_backend('qasm_simulator')
job_sim = execute(qc, backend_sim, shots=1024)
result_sim = job_sim.result()
print(result_sim.get_counts(qc))
