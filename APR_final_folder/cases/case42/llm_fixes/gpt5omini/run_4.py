
from qiskit import Aer, QuantumRegister, ClassicalRegister, QuantumCircuit, execute
from qiskit.visualization import plot_histogram
from math import pi

backend = Aer.get_backend('qasm_simulator')
shots = 8192

n0 = 0
n1 = 0

for i in range(10):
    # Create fresh registers and circuit each iteration
    qr = QuantumRegister(4, name="qr")
    cr = ClassicalRegister(4, name="cr")
    qc = QuantumCircuit(qr, cr, name="solve_linear_sys")

    # Set the input |b> state
    qc.x(qr[2])

    # Phase estimation (as in original)
    qc.h(qr[0])
    qc.h(qr[1])
    qc.u1(pi, qr[0])
    qc.u1(pi/2, qr[1])
    qc.cx(qr[1], qr[2])

    # Inverse QFT (as in original)
    qc.h(qr[0])
    qc.cu1(-pi/2, qr[0], qr[1])
    qc.h(qr[1])

    # R(lambda^-1) rotation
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
    job = execute(qc, backend=backend, shots=shots)
    result = job.result()

    # Get counts robustly and avoid KeyError using dict.get
    counts = result.get_counts('solve_linear_sys')
    n0 += counts.get('1000', 0)
    n1 += counts.get('1100', 0)

    # Print and plot
    print(counts)
    plot_histogram(counts)

    # compute ratio safely
    p = n0 / n1 if n1 != 0 else float('inf')
    print("n0 =", n0, "n1 =", n1, "p =", p)
