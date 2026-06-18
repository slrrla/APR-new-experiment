from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# Registers
m_qubit = QuantumRegister(1, 'm')
search_register = QuantumRegister(4, 's')
ancillaries = QuantumRegister(3, 'a')
result_register = ClassicalRegister(4, 'c')

# Put quantum registers first, classical last
circuit = QuantumCircuit(search_register, m_qubit, ancillaries, result_register)

# Prepare m qubit in |-> for phase kickback
circuit.x(m_qubit[0])
circuit.h(m_qubit[0])

# Put search qubits into uniform superposition
circuit.h(search_register)

for _ in range(2):
    # --- Oracle: compute two terms into ancillas ---
    # Term A = S1 AND (NOT S2) AND S3
    circuit.x(search_register[2])
    circuit.ccx(search_register[1], search_register[2], ancillaries[0])      # anc0 = S1 & !S2
    circuit.ccx(search_register[3], ancillaries[0], ancillaries[1])         # anc1 = S3 & anc0  -> A
    circuit.x(search_register[2])

    # Term B = S0 AND S1
    circuit.ccx(search_register[0], search_register[1], ancillaries[2])     # anc2 = B

    # Combine A and B into a single control on m (OR): use inverted-controls trick
    # invert ancillas, do a Toffoli on anc1 & anc2 -> m, then invert ancillas back
    circuit.x(ancillaries)                                                 # invert anc0, anc1, anc2
    circuit.ccx(ancillaries[1], ancillaries[2], m_qubit[0])                # flip m when !A && !B
    circuit.x(ancillaries)                                                 # restore ancillas
    # NOTE: do NOT apply extra X on m_qubit here: m is prepared in |->, so this CCX produces the phase

    # Uncompute ancillas: reverse compute sequence for B then A (do not use reset)
    circuit.ccx(search_register[0], search_register[1], ancillaries[2])     # uncompute B

    # Uncompute A (reverse of its compute block)
    circuit.x(search_register[2])
    circuit.ccx(search_register[3], ancillaries[0], ancillaries[1])
    circuit.ccx(search_register[1], search_register[2], ancillaries[0])
    circuit.x(search_register[2])

    # --- Diffusion (inversion about the mean) ---
    circuit.h(search_register)
    circuit.x(search_register)

    # Use ancillas to implement a multi-controlled operation
    circuit.ccx(search_register[0], search_register[1], ancillaries[0])
    circuit.ccx(search_register[2], ancillaries[0], ancillaries[1])
    circuit.ccx(search_register[3], ancillaries[1], m_qubit[0])             # multi-control -> m (phase flip via |->)

    # Uncompute ancillas used for the diffusion (reverse the build)
    circuit.ccx(search_register[2], ancillaries[0], ancillaries[1])
    circuit.ccx(search_register[0], search_register[1], ancillaries[0])

    circuit.x(search_register)
    circuit.h(search_register)

# Measure search register
circuit.measure(search_register, result_register)

# Run the circuit
backend_sim = Aer.get_backend('qasm_simulator')
job_sim = execute(circuit, backend_sim, shots=1024)
result_sim = job_sim.result()
print(result_sim.get_counts(circuit))
