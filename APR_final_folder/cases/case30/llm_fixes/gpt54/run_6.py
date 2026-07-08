circuit.reset(ancillaries)
...
circuit.reset(ancillaries)


from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import Aer

# Registers
m_qubit = QuantumRegister(1, "m")
search_register = QuantumRegister(4, "s")
anc = QuantumRegister(3, "anc")
result_register = ClassicalRegister(4, "c")

circuit = QuantumCircuit(search_register, result_register, m_qubit, anc)

# --- Initialization ---
# Put m qubit into |->
circuit.x(m_qubit[0])
circuit.h(m_qubit[0])

# Put search qubits into uniform superposition
circuit.h(search_register)

def oracle(qc, s, m, a):
    """
    Marks states satisfying:
        (s0 AND s1) OR (s1 AND NOT s2 AND s3)

    ancilla usage:
      a[0] = intermediate for (s1 AND NOT s2)
      a[1] = clause2 = (s1 AND NOT s2 AND s3)
      a[2] = clause1 = (s0 AND s1)
    """
    # Compute clause2 = s1 & ~s2 & s3 into a[1]
    qc.x(s[2])
    qc.ccx(s[1], s[2], a[0])   # a[0] = s1 & ~s2
    qc.ccx(s[3], a[0], a[1])   # a[1] = s3 & a[0]
    qc.x(s[2])

    # Compute clause1 = s0 & s1 into a[2]
    qc.ccx(s[0], s[1], a[2])

    # Apply phase flip if clause1 OR clause2 is true.
    # Using De Morgan:
    # OR(a[1], a[2]) = NOT( NOT a[1] AND NOT a[2] )
    qc.x(a[1])
    qc.x(a[2])
    qc.ccx(a[1], a[2], m[0])
    qc.x(a[1])
    qc.x(a[2])
    qc.x(m[0])  # convert NAND-style trigger into OR-trigger on |->
    
    # Uncompute clause1 and clause2
    qc.ccx(s[0], s[1], a[2])

    qc.x(s[2])
    qc.ccx(s[3], a[0], a[1])
    qc.ccx(s[1], s[2], a[0])
    qc.x(s[2])

def diffusion(qc, s, m, a):
    """
    Standard Grover diffusion on 4 search qubits.
    Uses m[0] prepared in |->
    """
    qc.h(s)
    qc.x(s)

    # Multi-controlled phase flip on |1111>
    qc.ccx(s[0], s[1], a[0])
    qc.ccx(s[2], a[0], a[1])
    qc.ccx(s[3], a[1], m[0])

    # Uncompute ancillas
    qc.ccx(s[2], a[0], a[1])
    qc.ccx(s[0], s[1], a[0])

    qc.x(s)
    qc.h(s)

# Number of Grover iterations for N=16 and 6 marked states is ~1.
# Using 2 is possible but not optimal; keep 2 to preserve original structure.
for _ in range(2):
    oracle(circuit, search_register, m_qubit, anc)
    diffusion(circuit, search_register, m_qubit, anc)

# Measure
circuit.measure(search_register, result_register)

# Simulate
backend_sim = Aer.get_backend("qasm_simulator")
job_sim = backend_sim.run(circuit, shots=1024)
result_sim = job_sim.result()

print(result_sim.get_counts(circuit))


    from qiskit_aer import Aer
    

    from qiskit import Aer
    

    job = backend.run(circuit, shots=1024)
    

    from qiskit import execute
    job = execute(circuit, backend, shots=1024)
    

    for q in search_register:
        circuit.h(q)