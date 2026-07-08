
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# Registers
search = QuantumRegister(4, 's')
m = QuantumRegister(1, 'm')           # oracle target prepared in |-> for phase kickback
anc = QuantumRegister(3, 'anc')       # ancillas used for computing partial terms
creg = ClassicalRegister(4, 'c')

circuit = QuantumCircuit(search, m, anc, creg)

# Prepare m in |-> (so controlled-X onto m gives a phase flip)
circuit.x(m[0])
circuit.h(m[0])

# Put search qubits into superposition
circuit.h(search)

# Number of Grover iterations (for 4 qubits searching 2 solutions, 2 iterations used originally)
for _ in range(2):

    # --- Oracle: mark states satisfying (S0*S1) + (S1 * !S2 * S3) ---
    # Compute term1 = S1 & ~S2 & S3 into anc[1] (use anc[0] as helper)
    circuit.x(search[2])
    circuit.ccx(search[1], search[2], anc[0])   # anc[0] = S1 & ~S2
    circuit.ccx(search[3], anc[0], anc[1])       # anc[1] = anc[0] & S3 = S1 & ~S2 & S3
    circuit.x(search[2])                         # restore search[2]

    # Compute term2 = S0 & S1 into anc[2]
    circuit.ccx(search[0], search[1], anc[2])    # anc[2] = S0 & S1

    # OR anc[1] and anc[2] into m using De Morgan:
    # OR(a,b) = NOT( AND(NOT a, NOT b) )
    # invert anc[1], anc[2], compute AND into m, revert ancillas, flip m to get OR
    circuit.x(anc[1])
    circuit.x(anc[2])
    circuit.ccx(anc[1], anc[2], m[0])
    circuit.x(anc[1])
    circuit.x(anc[2])
    circuit.x(m[0])   # final flip to convert AND(NOT a, NOT b) -> OR (a,b) with m prepared for phase-kickback

    # Uncompute ancillas to return them to |0> (reverse the computation order)
    # Uncompute anc[2] (term2)
    circuit.ccx(search[0], search[1], anc[2])    # undo anc[2]

    # Uncompute anc[1] and anc[0] (reverse of earlier sequence)
    circuit.x(search[2])
    circuit.ccx(search[3], anc[0], anc[1])
    circuit.ccx(search[1], search[2], anc[0])
    circuit.x(search[2])

    # --- Diffusion (inversion about the mean) on 'search' register ---
    # Standard pattern: H, X on all, multi-controlled Z (via H on one target + MCX), then undo
    circuit.h(search)
    circuit.x(search)

    # Implement multi-controlled Z using last search qubit as target:
    # H on target turns Z into X, use MCX (requires ancillas) then H again
    circuit.h(search[3])
    circuit.mcx([search[0], search[1], search[2]], search[3], anc[:2])  # uses first two ancillas as workspace
    circuit.h(search[3])

    circuit.x(search)
    circuit.h(search)

# Measure search register
circuit.measure(search, creg)

# Run the circuit
backend_sim = Aer.get_backend('qasm_simulator')
job_sim = execute(circuit, backend_sim, shots=1024)
result_sim = job_sim.result()
print(result_sim.get_counts(circuit))
