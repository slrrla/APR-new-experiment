
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# Registers
m_qubit = QuantumRegister(1, 'm')
search_register = QuantumRegister(4, 's')
result_register = ClassicalRegister(4, 'c')
ancillaries = QuantumRegister(3, 'a')

# Circuit
circuit = QuantumCircuit(search_register, m_qubit, ancillaries, result_register)

# Prepare marker qubit in |-> (for phase kickback)
circuit.x(m_qubit[0])
circuit.h(m_qubit[0])

# Put search qubits into uniform superposition
circuit.h(search_register)

# Number of Grover iterations (example uses 2)
for _ in range(2):

    # --- Oracle: f(s) = (s0 AND s1) OR (s1 AND (NOT s2) AND s3) ---
    # Compute t1 = s0 & s1 -> ancillaries[0]
    circuit.ccx(search_register[0], search_register[1], ancillaries[0])

    # Compute t2 = s1 & (~s2) -> ancillaries[1]
    circuit.x(search_register[2])
    circuit.ccx(search_register[1], search_register[2], ancillaries[1])
    circuit.x(search_register[2])

    # Compute t2_final = t2 & s3 -> ancillaries[2]
    circuit.ccx(ancillaries[1], search_register[3], ancillaries[2])

    # Compute OR(t1, t2_final) into the marker by De Morgan:
    # flip ancillaries[0] and ancillaries[2], CCX into m, flip back, then flip m to convert (~a & ~b) -> (a OR b)
    circuit.x(ancillaries[0])
    circuit.x(ancillaries[2])
    circuit.ccx(ancillaries[0], ancillaries[2], m_qubit[0])
    circuit.x(ancillaries[0])
    circuit.x(ancillaries[2])
    # convert the (~a & ~b) controlled flip into OR-controlled flip
    circuit.x(m_qubit[0])

    # Uncompute ancillas (reverse of compute steps)
    circuit.ccx(ancillaries[1], search_register[3], ancillaries[2])
    circuit.x(search_register[2])
    circuit.ccx(search_register[1], search_register[2], ancillaries[1])
    circuit.x(search_register[2])
    circuit.ccx(search_register[0], search_register[1], ancillaries[0])

    # --- Diffusion (inversion about the mean) on search_register ---
    circuit.h(search_register)
    circuit.x(search_register)

    # Use ancillas to build 4-qubit multi-controlled Z:
    # anc0 = s0 & s1, anc1 = s2 & s3, anc2 = anc0 & anc1 -> then Z on anc2
    circuit.ccx(search_register[0], search_register[1], ancillaries[0])
    circuit.ccx(search_register[2], search_register[3], ancillaries[1])
    circuit.ccx(ancillaries[0], ancillaries[1], ancillaries[2])

    # Phase flip
    circuit.z(ancillaries[2])

    # Uncompute ancillas
    circuit.ccx(ancillaries[0], ancillaries[1], ancillaries[2])
    circuit.ccx(search_register[2], search_register[3], ancillaries[1])
    circuit.ccx(search_register[0], search_register[1], ancillaries[0])

    circuit.x(search_register)
    circuit.h(search_register)

# Measure search register
circuit.measure(search_register, result_register)

# Execute on qasm simulator
backend_sim = Aer.get_backend('qasm_simulator')
job_sim = execute(circuit, backend_sim, shots=1024)
result_sim = job_sim.result()
print(result_sim.get_counts(circuit))
