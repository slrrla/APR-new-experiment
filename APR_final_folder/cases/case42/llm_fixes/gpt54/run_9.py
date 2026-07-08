from math import pi

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram

backend = AerSimulator()

# Initialize totals
n0 = 0
n1 = 0
last_counts = None

for i in range(10):
    # Create fresh registers/circuit each iteration
    qr = QuantumRegister(4, name="qr")
    cr = ClassicalRegister(4, name="cr")
    qc = QuantumCircuit(qr, cr, name="solve_linear_sys")

    # Set the input |b> state
    qc.x(qr[2])

    # Phase estimation circuit
    qc.h(qr[0])
    qc.h(qr[1])
    qc.p(pi, qr[0])          # old: u1(pi, qr[0])
    qc.p(pi / 2, qr[1])      # old: u1(pi/2, qr[1])
    qc.cx(qr[1], qr[2])

    # Inverse QFT
    qc.h(qr[0])
    qc.cp(-pi / 2, qr[0], qr[1])   # old: cu1(-pi/2, ...)
    qc.h(qr[1])

    # R(lambda^-1) rotation
    qc.x(qr[1])
    qc.cu(pi / 16, 0, 0, 0, qr[0], qr[3])   # old: cu3(pi/16, 0, 0, ...)
    qc.cu(pi / 8, 0, 0, 0, qr[1], qr[3])    # old: cu3(pi/8, 0, 0, ...)

    # Uncomputation
    qc.x(qr[1])
    qc.h(qr[1])
    qc.cp(pi / 2, qr[0], qr[1])    # old: cu1(pi/2, ...)
    qc.h(qr[0])

    qc.cx(qr[1], qr[2])
    qc.p(-pi / 2, qr[1])           # old: u1(-pi/2, ...)
    qc.p(-pi, qr[0])               # old: u1(-pi, ...)

    qc.h(qr[1])
    qc.h(qr[0])

    # Measure all qubits
    qc.measure(qr, cr)

    # Transpile and run
    tqc = transpile(qc, backend)
    job = backend.run(tqc, shots=8192)
    result = job.result()

    counts = result.get_counts(tqc)
    last_counts = counts

    # Safely accumulate counts
    n0 += counts.get('1000', 0)
    n1 += counts.get('1100', 0)

    print(f"Iteration {i + 1} counts: {counts}")
    print(f"n0 = {n0}")
    print(f"n1 = {n1}")

    if n1 != 0:
        p = n0 / n1
        print(f"p = {p}")
    else:
        print("p = undefined (n1 is 0)")

# Optional: plot histogram for the last run
if last_counts is not None:
    fig = plot_histogram(last_counts)
    # If running in a notebook, displaying `fig` is enough.
    # In a script, you may need:
    # import matplotlib.pyplot as plt
    # plt.show()


  from qiskit import Aer, execute
  backend = Aer.get_backend('qasm_simulator')