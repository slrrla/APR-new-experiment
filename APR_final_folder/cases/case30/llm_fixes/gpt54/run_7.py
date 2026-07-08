circuit.x(ancillaries)
circuit.ccx(ancillaries[1], ancillaries[2], m_qubit[0])
circuit.x(ancillaries)
circuit.x(m_qubit)


from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import Aer

# Registers
m_qubit = QuantumRegister(1, "m")          # phase ancilla
search = QuantumRegister(4, "s")           # s0, s1, s2, s3
anc = QuantumRegister(3, "anc")            # workspace ancillas
c = ClassicalRegister(4, "c")

qc = QuantumCircuit(search, c, m_qubit, anc)

# --- Helper subroutines ---

def oracle_mark(qc, search, anc, m):
    """
    Marks states satisfying:
        f = (s0 & s1) OR (s1 & ~s2 & s3)
    using phase kickback through m prepared in |->
    anc[0], anc[1], anc[2] are workspace qubits initially |0>.
    """

    s0, s1, s2, s3 = search[0], search[1], search[2], search[3]

    # term1 = s0 & s1 -> anc[2]
    qc.ccx(s0, s1, anc[2])

    # term2 = s1 & ~s2 & s3 -> anc[1]
    # first build (s1 & ~s2) in anc[0], then combine with s3 into anc[1]
    qc.x(s2)
    qc.ccx(s1, s2, anc[0])
    qc.ccx(s3, anc[0], anc[1])
    qc.x(s2)

    # Compute OR(term1, term2) into m via De Morgan:
    # a OR b = NOT((NOT a) AND (NOT b))
    qc.x(anc[1])
    qc.x(anc[2])
    qc.ccx(anc[1], anc[2], m[0])
    qc.x(m[0])          # convert NAND-like effect into OR on the target
    qc.x(anc[2])
    qc.x(anc[1])

    # Uncompute term2
    qc.x(s2)
    qc.ccx(s3, anc[0], anc[1])
    qc.ccx(s1, s2, anc[0])
    qc.x(s2)

    # Uncompute term1
    qc.ccx(s0, s1, anc[2])


def diffusion(qc, search, anc, m):
    """
    Standard Grover diffusion on 4 search qubits.
    Uses m in |-> for phase kickback and anc as workspace.
    """
    qc.h(search)
    qc.x(search)

    # Phase flip on |1111>
    # Compute q0&q1 -> anc[0], then q2&anc[0] -> anc[1], then q3&anc[1] controls X on m
    qc.ccx(search[0], search[1], anc[0])
    qc.ccx(search[2], anc[0], anc[1])
    qc.ccx(search[3], anc[1], m[0])

    # Uncompute
    qc.ccx(search[2], anc[0], anc[1])
    qc.ccx(search[0], search[1], anc[0])

    qc.x(search)
    qc.h(search)


# --- Initialization ---

# Put phase ancilla into |->
qc.x(m_qubit[0])
qc.h(m_qubit[0])

# Put search qubits into uniform superposition
qc.h(search)

# Number of Grover iterations:
# N = 16, number of marked states M = 4
# optimal iterations ~ floor(pi/4 * sqrt(N/M)) = floor(pi/4 * 2) = 1
iterations = 1

for _ in range(iterations):
    oracle_mark(qc, search, anc, m_qubit)
    diffusion(qc, search, anc, m_qubit)

# Measure search register
qc.measure(search, c)

# Run
backend = Aer.get_backend("qasm_simulator")
job = backend.run(qc, shots=1024)
result = job.result()

print(result.get_counts(qc))


  from qiskit_aer import Aer
  

  job = backend.run(circuit, shots=1024)
  

  from qiskit import execute
  job = execute(circuit, backend, shots=1024)
  

  for q in search:
      qc.h(q)