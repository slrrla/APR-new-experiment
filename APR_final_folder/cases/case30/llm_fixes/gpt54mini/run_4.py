from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit import transpile

# Registers
m_qubit = QuantumRegister(1, name="m")
search_register = QuantumRegister(4, name="s")
ancillaries = QuantumRegister(3, name="a")
result_register = ClassicalRegister(4, name="c")

circuit = QuantumCircuit(search_register, m_qubit, ancillaries, result_register)

# Put marker qubit into |->
circuit.x(m_qubit[0])
circuit.h(m_qubit[0])

# Put search qubits into uniform superposition
circuit.h(search_register)

def oracle(qc):
    # Compute term1 = s1 AND NOT s2 AND s3 into a0/a1
    qc.x(search_register[2])
    qc.ccx(search_register[1], search_register[2], ancillaries[0])
    qc.ccx(search_register[3], ancillaries[0], ancillaries[1])
    qc.x(search_register[2])

    # Compute term2 = s0 AND s1 into a2
    qc.ccx(search_register[0], search_register[1], ancillaries[2])

    # Flip marker if (term1 OR term2) is satisfied
    # This implementation assumes the two terms are combined via a controlled flip
    # and then uncomputed afterward.
    qc.x(ancillaries)
    qc.ccx(ancillaries[1], ancillaries[2], m_qubit[0])
    qc.x(ancillaries)

    # Uncompute ancillas
    qc.ccx(search_register[0], search_register[1], ancillaries[2])
    qc.x(search_register[2])
    qc.ccx(search_register[3], ancillaries[0], ancillaries[1])
    qc.ccx(search_register[1], search_register[2], ancillaries[0])
    qc.x(search_register[2])

def diffusion(qc):
    qc.h(search_register)
    qc.x(search_register)

    # Multi-controlled Z on |1111> using one ancilla-free phase kickback via marker qubit is not correct here,
    # so implement the standard inversion-about-mean pattern using a phase flip on |0000>.
    qc.h(search_register[3])
    qc.mcx(search_register[0:3], search_register[3])
    qc.h(search_register[3])

    qc.x(search_register)
    qc.h(search_register)

# Grover iterations
for _ in range(2):
    oracle(circuit)
    diffusion(circuit)

# Measure search register
circuit.measure(search_register, result_register)

# Run simulation
backend_sim = AerSimulator()
tqc = transpile(circuit, backend_sim)
job_sim = backend_sim.run(tqc, shots=1024)
result_sim = job_sim.result()

print(result_sim.get_counts())
