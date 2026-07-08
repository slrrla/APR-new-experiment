from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, execute
from qiskit.providers.aer import AerSimulator
from qiskit.visualization import plot_histogram
from math import pi

backend = AerSimulator()

n0 = 0
n1 = 0

for i in range(10):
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

    # Quantum inverse Fourier transform
    qc.h(qr[0])
    qc.cp(-pi / 2, qr[0], qr[1])
    qc.h(qr[1])

    # R(lambda^-1) rotation
    qc.x(qr[1])
    qc.cry(pi / 16, qr[0], qr[3])
    qc.cry(pi / 8, qr[1], qr[3])
    qc.x(qr[1])

    # Uncomputation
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

    job = execute(qc, backend=backend, shots=8192)
    result = job.result()
    counts = result.get_counts(qc)

    # Safely accumulate counts
    n0 += counts.get('1000', 0)
    n1 += counts.get('1100', 0)

    print(counts)

    if n1 != 0:
        p = n0 / n1
        print(n0)
        print(n1)
        print(p)
    else:
        print(n0)
        print(n1)
        print("p undefined because n1 is zero")

    plot_histogram(counts)
