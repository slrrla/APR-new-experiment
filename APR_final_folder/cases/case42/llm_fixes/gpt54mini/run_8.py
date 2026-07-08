counts = result.get_counts(qc)


counts = result.get_counts("solve_linear_sys")


from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
from math import pi

backend = AerSimulator()

# Registers
qr = QuantumRegister(4, name="qr")
cr = ClassicalRegister(4, name="cr")

n0 = 0
n1 = 0

for i in range(10):
    # Build a fresh circuit each iteration
    qc = QuantumCircuit(qr, cr, name="solve_linear_sys")

    # Initialize |b>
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

    # Measure once at the end
    qc.measure(qr, cr)

    # Execute
    tqc = transpile(qc, backend)
    job = backend.run(tqc, shots=8192)
    result = job.result()
    counts = result.get_counts()

    # Safely accumulate counts if bitstrings exist
    n0 += counts.get('1000', 0)
    n1 += counts.get('1100', 0)

    print(f"Iteration {i + 1}: {counts}")

    # Optional histogram per iteration
    # plot_histogram(counts)

    # Print running ratio if meaningful
    if n1 != 0:
        p = n0 / n1
        print("n0 =", n0)
        print("n1 =", n1)
        print("p  =", p)
    else:
        print("n0 =", n0)
        print("n1 =", n1)
        print("p  = undefined (n1 = 0)")