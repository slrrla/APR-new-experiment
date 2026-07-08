from math import pi
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit.visualization import plot_histogram
from qiskit_aer import Aer

backend = Aer.get_backend('qasm_simulator')

# Initialize totals
n0 = 0
n1 = 0

for i in range(10):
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

    # R(lambda^-1) rotation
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

    # Measurement
    qc.measure(qr[0], cr[0])
    qc.measure(qr[1], cr[1])
    qc.measure(qr[2], cr[2])
    qc.measure(qr[3], cr[3])

    tqc = transpile(qc, backend)
    job = backend.run(tqc, shots=8192)
    result = job.result()

    counts = result.get_counts(qc)

    # Safely accumulate counts
    n0 += counts.get('1000', 0)
    n1 += counts.get('1100', 0)

    print(counts)
    plot_histogram(counts)

    # Avoid division by zero
    if n1 != 0:
        p = n0 / n1
        print(n0)
        print(n1)
        print(p)
    else:
        print(n0)
        print(n1)
        print("p is undefined because n1 = 0")
