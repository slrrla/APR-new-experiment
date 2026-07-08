
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# Registers (quantum registers first, classical last)
search = QuantumRegister(4, 'search')
m = QuantumRegister(1, 'm')           # oracle phase-ancilla prepared in |->
anc = QuantumRegister(3, 'anc')       # ancillas for intermediate computations and mct
creg = ClassicalRegister(4, 'result')
qc = QuantumCircuit(search, m, anc, creg)

# Prepare m qubit in |->
qc.x(m[0])
qc.h(m[0])

# Put search qubits into superposition
qc.h(search)

iterations = 2
for _ in range(iterations):
    # --- Build ancilla flags ---
    # Flag A = S1 & !S2 & S3  (store in anc[1])
    qc.x(search[2])  # invert S2 for !S2
    qc.ccx(search[1], search[2], anc[0])        # anc[0] = S1 & !S2
    qc.ccx(search[3], anc[0], anc[1])           # anc[1] = S3 & (S1 & !S2)
    qc.x(search[2])  # restore S2

    # Flag B = S0 & S1 (store in anc[2])
    qc.ccx(search[0], search[1], anc[2])

    # --- Oracle: flip phase of marked states using m qubit as phase ancilla ---
    # m ^= anc[1] OR anc[2]  implemented as: CX(anc1,m); CX(anc2,m); CCX(anc1,anc2,m)
    qc.cx(anc[1], m[0])
    qc.cx(anc[2], m[0])
    qc.ccx(anc[1], anc[2], m[0])
    # (no extra X on ancillas or m)

    # Uncompute ancilla flags (reverse the computations)
    qc.ccx(search[0], search[1], anc[2])        # undo Flag B
    qc.ccx(search[3], anc[0], anc[1])           # undo part of Flag A
    qc.ccx(search[1], search[2], anc[0])
    # Note: the x(search[2]) used earlier already restored S2, so no further action needed

    # --- Diffusion (inversion about the mean) on the search register ---
    # Standard: H on all, X on all, multi-controlled Z on |1111> (equivalently controlled-Z using mct),
    #           then X and H to finish.
    qc.h(search)
    qc.x(search)

    # Implement multi-controlled Z on all search qubits:
    # Use H on the last qubit to turn target-X into target-Z and apply mct with last as target.
    qc.h(search[3])
    # Use mct: controls = search[0:3], target = search[3], ancillas = anc[0:2]
    qc.mct([search[0], search[1], search[2]], search[3], anc[:2], mode='basic')
    qc.h(search[3])

    qc.x(search)
    qc.h(search)

# Measure search register
qc.measure(search, creg)

# Run
backend = Aer.get_backend('qasm_simulator')
job = execute(qc, backend, shots=1024)
result = job.result()
print(result.get_counts(qc))
