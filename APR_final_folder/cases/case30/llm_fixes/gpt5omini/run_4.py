
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# Registers: keep classical register last for clarity
search = QuantumRegister(4, name='search')
m = QuantumRegister(1, name='m')           # phase ancilla (prepared in |->)
anc = QuantumRegister(3, name='anc')       # helper ancillas
cl = ClassicalRegister(4, name='cl')
qc = QuantumCircuit(search, m, anc, cl)

# Prepare phase ancilla in |->
qc.x(m[0])
qc.h(m[0])

# Put search qubits into equal superposition
qc.h(search)

# Number of Grover iterations
iterations = 2
for _ in range(iterations):
    # --- Oracle ---
    # Clause A: S1 AND (NOT S2) AND S3  -> produce flag in anc[1] (use anc[0] as intermediate)
    qc.x(search[2])                            # invert S2 for the NOT
    qc.ccx(search[1], search[2], anc[0])       # anc[0] = S1 & !S2
    qc.ccx(search[3], anc[0], anc[1])          # anc[1] = S3 & anc[0] = S1 & !S2 & S3
    qc.x(search[2])                            # restore S2

    # Clause B: S0 AND S1 -> produce flag in anc[2]
    qc.ccx(search[0], search[1], anc[2])

    # Combine flags (logical OR) onto phase ancilla m[0] in a reversible way:
    # OR(flag1, flag2) can be achieved by: CX(flag1, m); CX(flag2, m); CCX(flag1, flag2, m)
    qc.cx(anc[1], m[0])
    qc.cx(anc[2], m[0])
    qc.ccx(anc[1], anc[2], m[0])

    # Uncompute clause flags (reverse the earlier computations) to restore ancillas to |0>
    qc.ccx(search[0], search[1], anc[2])       # uncompute anc[2]
    qc.ccx(search[3], anc[0], anc[1])          # uncompute anc[1]
    qc.ccx(search[1], search[2], anc[0])       # uncompute anc[0]

    # --- Diffusion (inversion about mean) on search register ---
    qc.h(search)
    qc.x(search)
    # Implement multi-controlled Z using mcx: convert to MCX by using H on last qubit
    qc.h(search[3])
    # use anc as helper ancillas for mcx (needs some ancillas available)
    qc.mcx([search[0], search[1], search[2]], search[3], anc)  # multi-controlled X
    qc.h(search[3])
    qc.x(search)
    qc.h(search)

# Measure search register
qc.measure(search, cl)

# Run simulation
backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1024)
result = job.result()
print(result.get_counts(qc))
