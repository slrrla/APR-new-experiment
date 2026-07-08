circuit.x(ancillaries)
circuit.ccx(ancillaries[1], ancillaries[2], m_qubit[0])
circuit.x(ancillaries)
circuit.x(m_qubit)


circuit.reset(ancillaries)
...
circuit.reset(ancillaries)


circuit.x(ancillaries)
circuit.ccx(ancillaries[1], ancillaries[2], m_qubit[0])
circuit.x(ancillaries)


from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import Aer

# Registers
m_qubit = QuantumRegister(1, "m")
search_register = QuantumRegister(4, "s")
result_register = ClassicalRegister(4, "c")
anc = QuantumRegister(3, "anc")

circuit = QuantumCircuit(search_register, result_register, m_qubit, anc)

# --------------------------------------------------------------------
# Helper routines
# --------------------------------------------------------------------

def oracle(qc, s, m, a):
    """
    Mark states satisfying:
        (S0 AND S1) OR (S1 AND (NOT S2) AND S3)

    Uses:
      a[0], a[1] for the 3-literal term
      a[2] for the 2-literal term
    Applies a phase flip through the |-> ancilla m.
    """

    # Compute t1 = S1 * !S2 * S3 into a[1]
    qc.x(s[2])
    qc.ccx(s[1], s[2], a[0])      # a[0] = S1 & !S2
    qc.ccx(s[3], a[0], a[1])      # a[1] = S3 & a[0] = S1 & !S2 & S3
    qc.x(s[2])

    # Compute t2 = S0 * S1 into a[2]
    qc.ccx(s[0], s[1], a[2])

    # Apply phase flip for OR(t1, t2):
    # Since m is prepared in |->, an X on m gives a phase flip.
    # Flip m if either a[1] or a[2] is 1.
    qc.cx(a[1], m[0])
    qc.cx(a[2], m[0])
    qc.ccx(a[1], a[2], m[0])  # corrects parity to OR

    # Uncompute ancillas
    qc.ccx(s[0], s[1], a[2])

    qc.x(s[2])
    qc.ccx(s[3], a[0], a[1])
    qc.ccx(s[1], s[2], a[0])
    qc.x(s[2])


def diffusion(qc, s, a, m):
    """
    4-qubit Grover diffusion operator:
        H^n X^n (phase flip on |1111>) X^n H^n

    Uses ancillas a[0], a[1] and phase ancilla m in |->.
    """
    qc.h(s)
    qc.x(s)

    # Phase flip on |1111> using m in |->:
    # compute s0&s1 -> a0, then s2&a0 -> a1, then s3&a1 controls X on m
    qc.ccx(s[0], s[1], a[0])
    qc.ccx(s[2], a[0], a[1])
    qc.ccx(s[3], a[1], m[0])

    # Uncompute
    qc.ccx(s[2], a[0], a[1])
    qc.ccx(s[0], s[1], a[0])

    qc.x(s)
    qc.h(s)


# --------------------------------------------------------------------
# State preparation
# --------------------------------------------------------------------

# Prepare phase ancilla |-> = H X |0> or X H |0> both yield |-> up to convention?
# Standard is X then H: |0> -> |1> -> |->.
circuit.x(m_qubit[0])
circuit.h(m_qubit[0])

# Uniform superposition over search space
circuit.h(search_register)

# --------------------------------------------------------------------
# Grover iterations
# For N=16. If there are 3 marked states, optimal iterations ~ floor(pi/4*sqrt(16/3)) = 1.
# Running 2 iterations may overshoot, so use 1 by default.
# --------------------------------------------------------------------
num_iterations = 1

for _ in range(num_iterations):
    oracle(circuit, search_register, m_qubit, anc)
    diffusion(circuit, search_register, anc, m_qubit)

# Measure
circuit.measure(search_register, result_register)

# Simulate
backend_sim = Aer.get_backend("qasm_simulator")
job_sim = backend_sim.run(circuit, shots=1024)
result_sim = job_sim.result()

print(result_sim.get_counts(circuit))


    from qiskit_aer import Aer
    

    from qiskit import Aer
    

    from qiskit import execute
    job = execute(circuit, backend, shots=1024)
    

    job = backend.run(circuit, shots=1024)