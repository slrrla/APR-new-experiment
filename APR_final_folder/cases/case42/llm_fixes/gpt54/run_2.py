from math import pi
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit.visualization import plot_histogram
from qiskit_aer import Aer

backend = Aer.get_backend("qasm_simulator")

n0 = 0
n1 = 0
shots = 8192

for _ in range(10):
    # Create a fresh circuit each iteration
    qr = QuantumRegister(4, name="qr")
    cr = ClassicalRegister(4, name="cr")
    qc = QuantumCircuit(qr, cr, name="solve_linear_sys")

    # Set the input |b> state
    qc.x(qr[2])

    # Phase estimation circuit
    qc.h(qr[0])
    qc.h(qr[1])
    qc.p(pi, qr[0])
    qc.p(pi / 2, qr[1])
    qc.cx(qr[1], qr[2])

    # Inverse QFT
    qc.h(qr[0])
    qc.cp(-pi / 2, qr[0], qr[1])
    qc.h(qr[1])

    # Controlled rotation
    qc.x(qr[1])
    qc.cu(pi / 16, 0, 0, 0, qr[0], qr[3])
    qc.cu(pi / 8, 0, 0, 0, qr[1], qr[3])

    # Uncomputation
    qc.x(qr[1])
    qc.h(qr[1])
    qc.cp(pi / 2, qr[0], qr[1])
    qc.h(qr[0])

    qc.cx(qr[1], qr[2])
    qc.p(-pi / 2, qr[1])
    qc.p(-pi, qr[0])

    qc.h(qr[1])
    qc.h(qr[0])

    # Measure
    qc.measure(qr, cr)

    tqc = transpile(qc, backend)
    job = backend.run(tqc, shots=shots)
    result = job.result()
    counts = result.get_counts(qc)

    n0 += counts.get("1000", 0)
    n1 += counts.get("1100", 0)

    print(counts)
    plot_histogram(counts)

if n1 == 0:
    print("n0 =", n0)
    print("n1 =", n1)
    print("Cannot compute p = n0 / n1 because n1 is zero.")
else:
    p = n0 / n1
    print("n0 =", n0)
    print("n1 =", n1)
    print("p =", p)
