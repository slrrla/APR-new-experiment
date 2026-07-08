
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# Registers
search_register = QuantumRegister(4, 's')
m_qubit = QuantumRegister(1, 'm')
ancillaries = QuantumRegister(3, 'anc')
result_register = ClassicalRegister(4, 'c')

# Build circuit (quantum registers first, classical last)
circuit = QuantumCircuit(search_register, m_qubit, ancillaries, result_register)

# Prepare |-> on the oracle target qubit (for phase kick-back)
circuit.x(m_qubit)
circuit.h(m_qubit)

# Put search qubits into uniform superposition
circuit.h(search_register)

# Run two Grover iterations
for _ in range(2):

    # --- Oracle: compute ancillas for S1 * !S2 * S3 and S0 * S1 ---
    # Compute anc0 = S1 AND (NOT S2)
    circuit.x(search_register[2])
    circuit.ccx(search_register[1], search_register[2], ancillaries[0])
    # Compute anc1 = S3 AND anc0  (so anc1 = S1 * !S2 * S3)
    circuit.ccx(search_register[3], ancillaries[0], ancillaries[1])
    # restore S2
    circuit.x(search_register[2])

    # Compute anc2 = S0 AND S1
    circuit.ccx(search_register[0], search_register[1], ancillaries[2])

    # Use ancillas to flip the m qubit when (anc1 OR anc2) is true.
    # (The original code used X wrappers and then a Toffoli into m; keep that logic.)
    circuit.x(ancillaries)                         # invert ancillas (for NOR trick used)
    circuit.ccx(ancillaries[1], ancillaries[2], m_qubit[0])
    circuit.x(ancillaries)
    circuit.x(m_qubit)                             # match original sequence

    # --- Uncompute oracle ancillas (reverse the compute steps above) ---
    # Reverse of ccx(search_register[0], search_register[1], ancillaries[2])
    circuit.ccx(search_register[0], search_register[1], ancillaries[2])
    # Reverse the earlier block computing anc1 which used S2 inversion
    circuit.x(search_register[2])
    circuit.ccx(search_register[3], ancillaries[0], ancillaries[1])
    circuit.ccx(search_register[1], search_register[2], ancillaries[0])
    circuit.x(search_register[2])
    # Now ancillaries are returned to |000>

    # --- Diffusion (inversion about the mean) ---
    circuit.h(search_register)
    circuit.x(search_register)

    # Build multi-controlled phase flip using ancillas (on the transformed search qubits)
    circuit.ccx(search_register[0], search_register[1], ancillaries[0])
    circuit.ccx(search_register[2], ancillaries[0], ancillaries[1])
    circuit.ccx(search_register[3], ancillaries[1], m_qubit[0])

    # Uncompute ancillas used for diffusion (reverse the two CCX steps)
    circuit.ccx(search_register[2], ancillaries[0], ancillaries[1])
    circuit.ccx(search_register[0], search_register[1], ancillaries[0])

    # Finish diffusion
    circuit.x(search_register)
    circuit.x(m_qubit)
    circuit.h(search_register)

    # ancillaries have been coherently returned to |000> above

# Measure search register into classical bits
circuit.measure(search_register, result_register)

# Execute
backend_sim = Aer.get_backend('qasm_simulator')
job_sim = execute(circuit, backend_sim, shots=1024)
result_sim = job_sim.result()
print(result_sim.get_counts(circuit))
