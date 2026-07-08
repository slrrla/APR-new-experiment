from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

# Registers
m_qubit = QuantumRegister(1, "m")
search_register = QuantumRegister(4, "s")
ancillaries = QuantumRegister(3, "a")
result_register = ClassicalRegister(4, "c")

circuit = QuantumCircuit(search_register, result_register, m_qubit, ancillaries)

# Prepare phase ancilla |->
circuit.x(m_qubit[0])
circuit.h(m_qubit[0])

# Put search qubits into superposition
circuit.h(search_register)

for _ in range(2):
    # -------------------------
    # Oracle compute
    # f1 = S1 * !S2 * S3  -> ancillaries[1]
    # f2 = S0 * S1        -> ancillaries[2]
    # mark if f1 OR f2
    # Using DeMorgan: f1 OR f2 = NOT((NOT f1) AND (NOT f2))
    # So flip phase when either anc[1] or anc[2] is 1
    # -------------------------

    # Compute f1 into ancillaries[1]
    circuit.x(search_register[2])
    circuit.ccx(search_register[1], search_register[2], ancillaries[0])
    circuit.ccx(search_register[3], ancillaries[0], ancillaries[1])
    circuit.x(search_register[2])

    # Compute f2 into ancillaries[2]
    circuit.ccx(search_register[0], search_register[1], ancillaries[2])

    # Phase kickback onto m_qubit for (f1 OR f2)
    circuit.x(ancillaries[1])
    circuit.x(ancillaries[2])
    circuit.ccx(ancillaries[1], ancillaries[2], m_qubit[0])
    circuit.x(ancillaries[1])
    circuit.x(ancillaries[2])
    circuit.x(m_qubit[0])

    # Uncompute oracle ancillas
    circuit.ccx(search_register[0], search_register[1], ancillaries[2])

    circuit.x(search_register[2])
    circuit.ccx(search_register[3], ancillaries[0], ancillaries[1])
    circuit.ccx(search_register[1], search_register[2], ancillaries[0])
    circuit.x(search_register[2])

    # -------------------------
    # Diffusion operator on search_register
    # -------------------------
    circuit.h(search_register)
    circuit.x(search_register)

    # Multi-controlled phase flip of |0000>
    circuit.ccx(search_register[0], search_register[1], ancillaries[0])
    circuit.ccx(search_register[2], ancillaries[0], ancillaries[1])
    circuit.ccx(search_register[3], ancillaries[1], m_qubit[0])

    # Uncompute diffusion workspace
    circuit.ccx(search_register[2], ancillaries[0], ancillaries[1])
    circuit.ccx(search_register[0], search_register[1], ancillaries[0])

    circuit.x(search_register)
    circuit.h(search_register)

# Measure
circuit.measure(search_register, result_register)

# Simulate
backend_sim = Aer.get_backend("aer_simulator")
compiled = transpile(circuit, backend_sim)
job_sim = backend_sim.run(compiled, shots=1024)
result_sim = job_sim.result()

print(result_sim.get_counts())
