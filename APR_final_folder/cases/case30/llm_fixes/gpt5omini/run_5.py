
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# registers (put classical last for clarity)
search_register = QuantumRegister(4, 'search')   # S0..S3
m_qubit = QuantumRegister(1, 'm')               # oracle ancilla prepared in |-> for phase kickback
ancillaries = QuantumRegister(3, 'anc')         # anc[0] will be used as OR result, anc[1]=p1, anc[2]=p2
result_register = ClassicalRegister(4, 'c')

circuit = QuantumCircuit(search_register, m_qubit, ancillaries, result_register)

# Prepare oracle ancilla in |-> state for phase kickback
circuit.x(m_qubit)
circuit.h(m_qubit)

# Put search qubits into equal superposition
circuit.h(search_register)

# number of Grover iterations (2 in your original)
for _ in range(2):

    # --- Oracle: compute p1 = S1 & !S2 & S3 into anc[1], compute p2 = S0 & S1 into anc[2] ---
    # Compute p1:
    circuit.x(search_register[2])                                   # !S2
    circuit.ccx(search_register[1], search_register[2], ancillaries[0])  # anc0 = S1 & !S2  (temporary)
    circuit.ccx(search_register[3], ancillaries[0], ancillaries[1])      # anc1 = S3 & (S1 & !S2) = p1
    circuit.ccx(search_register[1], search_register[2], ancillaries[0])  # uncompute anc0
    circuit.x(search_register[2])                                   # restore S2

    # Compute p2:
    circuit.ccx(search_register[0], search_register[1], ancillaries[2])  # anc2 = S0 & S1 = p2

    # Compute anc_or = p1 OR p2 into anc[0] using anc[0] as workspace (initially 0)
    # anc0 := p1 & p2
    circuit.ccx(ancillaries[1], ancillaries[2], ancillaries[0])
    # anc0 := (p1 & p2) XOR p1  => after cx(anc1,anc0)
    circuit.cx(ancillaries[1], ancillaries[0])
    # anc0 := prev XOR p2 => anc0 = p1 XOR p2 XOR (p1 & p2) = p1 OR p2
    circuit.cx(ancillaries[2], ancillaries[0])

    # Use anc_or (anc[0]) to flip m_qubit (m is in |-> so this is a phase flip on search states where anc_or=1)
    circuit.cx(ancillaries[0], m_qubit[0])

    # Uncompute anc_or, p2, p1 (reverse the steps)
    circuit.cx(ancillaries[2], ancillaries[0])
    circuit.cx(ancillaries[1], ancillaries[0])
    circuit.ccx(ancillaries[1], ancillaries[2], ancillaries[0])   # anc[0] restored to 0

    # uncompute p2
    circuit.ccx(search_register[0], search_register[1], ancillaries[2])

    # uncompute p1 (reverse of its compute)
    circuit.x(search_register[2])
    circuit.ccx(search_register[1], search_register[2], ancillaries[0])
    circuit.ccx(search_register[3], ancillaries[0], ancillaries[1])
    circuit.ccx(search_register[1], search_register[2], ancillaries[0])
    circuit.x(search_register[2])

    # --- Diffusion (inversion about average) ---
    # Standard pattern: H, X, multi-controlled Z, X, H.
    circuit.h(search_register)
    circuit.x(search_register)

    # Implement multi-controlled Z on |1111> using mcx with ancillas,
    # convert a multi-controlled Z to MCX by surrounding target qubit with H.
    circuit.h(search_register[3])  # make last qubit target for X-based MCX => implements Z
    # Use mcx: controls are first three search qubits, target is search_register[3], ancillaries used as workspace
    # Note: mcx signature differs across versions. Here we pass ancillas to support chained implementation.
    circuit.mcx([search_register[0], search_register[1], search_register[2]], search_register[3], ancillaries)
    circuit.h(search_register[3])

    circuit.x(search_register)
    circuit.h(search_register)
    # end diffusion

# measure search register
circuit.measure(search_register, result_register)

# run on qasm simulator
backend_sim = Aer.get_backend('qasm_simulator')
job_sim = execute(circuit, backend_sim, shots=1024)
result_sim = job_sim.result()
print(result_sim.get_counts(circuit))
