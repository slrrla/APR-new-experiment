
from qiskit import Aer, execute, QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit.visualization import plot_histogram
from math import pi

backend = Aer.get_backend('qasm_simulator')

n0 = 0
n1 = 0

for i in range(10):
    # build a fresh circuit each iteration
    qr = QuantumRegister(4, name="qr")
    cr = ClassicalRegister(4, name="cr")
    qc = QuantumCircuit(qr, cr, name="solve_linear_sys")

    # Set the input |b> state
    qc.x(qr[2])

    # Phase estimation part
    qc.h(qr[0])
    qc.h(qr[1])
    qc.u1(pi, qr[0])
    qc.u1(pi/2, qr[1])
    qc.cx(qr[1], qr[2])

    # Inverse QFT (partial)
    qc.h(qr[0])
    qc.cu1(-pi/2, qr[0], qr[1])
    qc.h(qr[1])

    # R (lambda^-1) rotation
    qc.x(qr[1])
    qc.cu3(pi/16, 0, 0, qr[0], qr[3])
    qc.cu3(pi/8, 0, 0, qr[1], qr[3])

    # Uncomputation
    qc.x(qr[1])
    qc.h(qr[1])
    qc.cu1(pi/2, qr[0], qr[1])
    qc.h(qr[0])

    qc.cx(qr[1], qr[2])
    qc.u1(-pi/2, qr[1])
    qc.u1(-pi, qr[0])

    qc.h(qr[1])
    qc.h(qr[0])

    # Measure all qubits
    qc.measure(qr, cr)

    # Execute
    job = execute(qc, backend=backend, shots=8192)
    result = job.result()

    # Get counts robustly and accumulate using .get to avoid KeyError
    counts = result.get_counts(qc)   # or result.get_counts("solve_linear_sys")
    n0 += counts.get('1000', 0)
    n1 += counts.get('1100', 0)

    # Print and plot per-iteration results
    print(counts)
    plot_histogram(counts)

# compute ratio safely
if n1 == 0:
    print("n1 is zero; cannot compute ratio")
else:
    p = n0 / n1
    print("n0 =", n0)
    print("n1 =", n1)
    print("n0/n1 =", p)
