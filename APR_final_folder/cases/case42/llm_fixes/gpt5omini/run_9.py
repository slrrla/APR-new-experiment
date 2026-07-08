
from qiskit import Aer, execute, QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit.visualization import plot_histogram
from math import pi

backend = Aer.get_backend('qasm_simulator')

n0 = 0
n1 = 0

for i in range(10):
    # Create fresh registers and circuit each iteration
    qr = QuantumRegister(4, name='qr')
    cr = ClassicalRegister(4, name='cr')
    qc = QuantumCircuit(qr, cr, name='solve_linear_sys')

    # Set the input |b> state
    qc.x(qr[2])

    # Phase estimation circuit
    qc.h(qr[0])
    qc.h(qr[1])
    qc.u1(pi, qr[0])
    qc.u1(pi/2, qr[1])
    qc.cx(qr[1], qr[2])

    # Inverse Quantum Fourier Transform (2 qubits)
    qc.h(qr[0])
    qc.cu1(-pi/2, qr[0], qr[1])
    qc.h(qr[1])

    # R(lambda^-1) rotation (controlled rotations onto ancilla qr[3])
    qc.x(qr[1])
    qc.cu3(pi/16, 0, 0, qr[0], qr[3])
    qc.cu3(pi/8, 0, 0, qr[1], qr[3])
    qc.x(qr[1])

    # Uncomputation (reverse of phase estimation)
    qc.h(qr[1])
    qc.cu1(pi/2, qr[0], qr[1])
    qc.h(qr[0])
    qc.cx(qr[1], qr[2])
    qc.u1(-pi/2, qr[1])
    qc.u1(-pi, qr[0])
    qc.h(qr[1])
    qc.h(qr[0])

    # Measure all qubits into classical bits
    qc.measure(qr, cr)

    job = execute(qc, backend=backend, shots=8192)
    result = job.result()
    counts = result.get_counts(qc)

    # Safely accumulate counts (use .get to avoid KeyError if bitstring absent)
    n0 += counts.get('1000', 0)
    n1 += counts.get('1100', 0)

    print("iteration", i, "counts:", counts)
    plot_histogram(counts)

# Avoid division by zero
if n1 == 0:
    print("n1 is zero; cannot compute ratio (division by zero).")
else:
    p = n0 / n1
    print("n0 =", n0, "n1 =", n1, "ratio n0/n1 =", p)
