
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

# Registers (quantum registers first, classical last)
search_register = QuantumRegister(4, name='s')
m_qubit = QuantumRegister(1, name='m')
ancillaries = QuantumRegister(3, name='a')
result_register = ClassicalRegister(4, name='c')

circuit = QuantumCircuit(search_register, m_qubit, ancillaries, result_register)

# Put M qubit into |-> (X then H)
circuit.x(m_qubit[0])
circuit.h(m_qubit[0])

# Put search qubits into superposition
circuit.h(search_register)

for _ in range(2):

    # ---- Oracle computation (compute ancillas) ----
    # Encode S1 * !S2 * S3 into ancillaries[1] using ancillaries[0] as helper:
    circuit.x(search_register[2])
    circuit.ccx(search_register[1], search_register[2], ancillaries[0])
    circuit.ccx(search_register[3], ancillaries[0], ancillaries[1])
    circuit.x(search_register[2])  # restore search_register[2]

    # Encode S0 * S1 into ancillaries[2]
    circuit.ccx(search_register[0], search_register[1], ancillaries[2])

    # Use ancillaries to flip m_qubit when (S0*S1) OR (S1*!S2*S3) holds.
    # (Keep the original logical combination approach; then uncompute ancillas below.)
    # Here we follow the original author's pattern: invert ancillas, do a Toffoli,
    # then restore. (Main point: uncompute ancillas afterwards rather than reset).
    circuit.x(ancillaries)  # invert all ancillaries (applies X to all 3)
    circuit.ccx(ancillaries[1], ancillaries[2], m_qubit[0])
    circuit.x(ancillaries)
    # Note: the code used an extra X on m_qubit in the original; keep it consistent
    circuit.x(m_qubit[0])

    # ---- Uncompute ancillaries used for oracle (unitary uncompute instead of reset) ----
    # Uncompute ancillaries[2] (S0*S1)
    circuit.ccx(search_register[0], search_register[1], ancillaries[2])

    # Uncompute ancillaries[1] and ancillaries[0] (reverse the earlier steps)
    # The compute sequence was: x(s2); ccx(s1,s2,anc0); ccx(s3,anc0,anc1); x(s2)
    # So the inverse is: x(s2); ccx(s3,anc0,anc1); ccx(s1,s2,anc0); x(s2)
    circuit.x(search_register[2])
    circuit.ccx(search_register[3], ancillaries[0], ancillaries[1])
    circuit.ccx(search_register[1], search_register[2], ancillaries[0])
    circuit.x(search_register[2])

    # ---- Diffusion (inversion about the mean) ----
    circuit.h(search_register)
    circuit.x(search_register)

    # Compute the AND of all search qubits into ancillaries and flip m_qubit as the multi-controlled result.
    circuit.ccx(search_register[0], search_register[1], ancillaries[0])
    circuit.ccx(search_register[2], ancillaries[0], ancillaries[1])
    circuit.ccx(search_register[3], ancillaries[1], m_qubit[0])

    circuit.x(search_register)
    circuit.x(m_qubit[0])
    circuit.h(search_register)

    # ---- Uncompute ancillaries used by diffusion (again, reverse the compute sequence) ----
    # Reverse the three CCX operations used above:
    circuit.ccx(search_register[3], ancillaries[1], m_qubit[0])  # undo last Toffoli (if it changed m)
    circuit.ccx(search_register[2], ancillaries[0], ancillaries[1])
    circuit.ccx(search_register[0], search_register[1], ancillaries[0])
    # (No reset; ancillaries are returned to |0> by uncomputation)

# Measure the search register into classical bits
circuit.measure(search_register, result_register)

# Run the circuit
backend_sim = Aer.get_backend('qasm_simulator')
job_sim = execute(circuit, backend_sim, shots=1024)
result_sim = job_sim.result()
print(result_sim.get_counts(circuit))
