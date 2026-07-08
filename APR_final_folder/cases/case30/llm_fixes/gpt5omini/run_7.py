
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# Initialize circuit
m_qubit = QuantumRegister(1, 'm')
search_register = QuantumRegister(4, 's')
result_register = ClassicalRegister(4, 'c')
ancillaries = QuantumRegister(3, 'a')
circuit = QuantumCircuit(search_register, m_qubit, ancillaries, result_register)

# Put M qubit into |-> for phase kickback
circuit.x(m_qubit[0])
circuit.h(m_qubit[0])

# Put search qubits into superposition
circuit.h(search_register)

for _ in range(2):

    # --- ORACLE ---
    # Compute ancillaries for term1: S1 AND (NOT S2) AND S3  -> anc[1]
    circuit.x( search_register[2] )
    circuit.ccx( search_register[1], search_register[2], ancillaries[0] )
    circuit.ccx( search_register[3], ancillaries[0], ancillaries[1] )
    circuit.x( search_register[2] )

    # Compute anc[2] = S0 AND S1
    circuit.ccx( search_register[0], search_register[1], ancillaries[2] )

    # Compute OR(anc[1], anc[2]) into the m qubit using De Morgan:
    # invert controls -> Toffoli -> invert back (no extra X on m)
    circuit.x(ancillaries[1])
    circuit.x(ancillaries[2])
    circuit.ccx(ancillaries[1], ancillaries[2], m_qubit[0])
    circuit.x(ancillaries[1])
    circuit.x(ancillaries[2])

    # Uncompute ancillaries (reverse of their computations)
    circuit.ccx( search_register[0], search_register[1], ancillaries[2] )

    circuit.x( search_register[2] )
    circuit.ccx( search_register[3], ancillaries[0], ancillaries[1] )
    circuit.ccx( search_register[1], search_register[2], ancillaries[0] )
    circuit.x( search_register[2] )

    # --- DIFFUSION (inversion about the mean) ---
    circuit.h(search_register)
    circuit.x(search_register)

    # compute ancilla chain: anc[0] = s0 & s1, anc[1] = s2 & anc[0]
    circuit.ccx( search_register[0], search_register[1], ancillaries[0] )
    circuit.ccx( search_register[2], ancillaries[0], ancillaries[1] )

    # Apply controlled-Z between anc[1] and s3 by H on s3, CX(anc[1], s3), H on s3
    circuit.h(search_register[3])
    circuit.cx(ancillaries[1], search_register[3])
    circuit.h(search_register[3])

    # Uncompute ancilla chain
    circuit.ccx( search_register[2], ancillaries[0], ancillaries[1] )
    circuit.ccx( search_register[0], search_register[1], ancillaries[0] )

    circuit.x(search_register)
    circuit.h(search_register)

# Measure search register
circuit.measure(search_register, result_register)

# Run the circuit
backend_sim = Aer.get_backend('qasm_simulator')
job_sim = execute(circuit, backend_sim, shots = 1024)
result_sim = job_sim.result()
print(result_sim.get_counts(circuit))
