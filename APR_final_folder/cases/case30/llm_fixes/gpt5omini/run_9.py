
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# Registers
search = QuantumRegister(4, 's')
m_qubit = QuantumRegister(1, 'm')
ancillaries = QuantumRegister(3, 'anc')
result_register = ClassicalRegister(4, 'c')

# Circuit
circuit = QuantumCircuit(search, m_qubit, ancillaries, result_register)

# Prepare m qubit in |-> for phase kickback
circuit.x(m_qubit)
circuit.h(m_qubit)

# Put search qubits into superposition
circuit.h(search)

# Number of Grover iterations (example 2)
for _ in range(2):
    # --- Oracle compute ---
    # Compute anc1 = S1 AND (NOT S2) AND S3 into ancillaries[1] (uses ancillaries[0] as temp)
    circuit.x(search[2])
    circuit.ccx(search[1], search[2], ancillaries[0])
    circuit.ccx(search[3], ancillaries[0], ancillaries[1])
    circuit.x(search[2])

    # Compute anc2 = S0 AND S1 into ancillaries[2]
    circuit.ccx(search[0], search[1], ancillaries[2])

    # Oracle: flip m_qubit when (anc1 OR anc2) is true using De Morgan (unitary)
    # anc1 OR anc2 = NOT( (NOT anc1) AND (NOT anc2) )
    circuit.x(ancillaries[1])
    circuit.x(ancillaries[2])
    circuit.ccx(ancillaries[1], ancillaries[2], m_qubit[0])
    circuit.x(ancillaries[1])
    circuit.x(ancillaries[2])
    # (do NOT apply an X on m_qubit here — that would break the phase encoding)

    # --- Oracle uncompute (reverse of compute) ---
    # Uncompute anc2
    circuit.ccx(search[0], search[1], ancillaries[2])

    # Uncompute anc1 (reverse the compute sequence exactly)
    circuit.x(search[2])
    circuit.ccx(search[3], ancillaries[0], ancillaries[1])
    circuit.ccx(search[1], search[2], ancillaries[0])
    circuit.x(search[2])

    # --- Diffusion (inversion about mean) using a multi-controlled Z (mcx) ---
    circuit.h(search)
    circuit.x(search)
    # Convert a multi-controlled-Z into a multi-controlled-X on the last qubit by H on target
    circuit.h(search[3])
    # Use ancillaries as helper qubits for the multi-controlled X
    # controls: search[0], search[1], search[2]; target: search[3]; ancillas: ancillaries[0:2]
    circuit.mcx([search[0], search[1], search[2]], search[3], ancillaries[:2])
    circuit.h(search[3])
    circuit.x(search)
    circuit.h(search)

# Measurement
circuit.measure(search, result_register)

# Execute
backend_sim = Aer.get_backend('qasm_simulator')
job_sim = execute(circuit, backend_sim, shots=1024)
result_sim = job_sim.result()
print(result_sim.get_counts(circuit))
