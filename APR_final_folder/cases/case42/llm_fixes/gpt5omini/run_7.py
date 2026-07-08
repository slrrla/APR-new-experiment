
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute
from qiskit.visualization import plot_histogram
from math import pi

backend = Aer.get_backend('qasm_simulator')  # or 'aer_simulator' on newer Aer
n0 = 0
n1 = 0
shots = 8192

for i in range(10):
    # Create fresh registers & circuit each iteration
    qr = QuantumRegister(4, name="qr")
    cr = ClassicalRegister(4, name="cr")
    qc = QuantumCircuit(qr, cr, name="solve_linear_sys")

    # Set the input |b>
    qc.x(qr[2])

    # Phase estimation setup
    qc.h(qr[0])
    qc.h(qr[1])
    qc.p(pi, qr[0])      # u1(pi)  -> p(pi)
    qc.p(pi/2, qr[1])    # u1(pi/2)
    qc.cx(qr[1], qr[2])

    # Inverse QFT (small two-qubit example)
    qc.h(qr[0])
    qc.cp(-pi/2, qr[0], qr[1])  # cu1(-pi/2) -> cp(-pi/2)
    qc.h(qr[1])

    # R(lambda^-1) controlled rotations (cu3 with phi=lam=0 equals Ry)
    qc.x(qr[1])
    qc.cry(pi/16, qr[0], qr[3])  # cu3(pi/16,0,0) -> cry(pi/16)
    qc.cry(pi/8, qr[1], qr[3])   # cu3(pi/8,0,0)  -> cry(pi/8)

    # Uncompute
    qc.x(qr[1])
    qc.h(qr[1])
    qc.cp(pi/2, qr[0], qr[1])    # cu1(pi/2) -> cp(pi/2)
    qc.h(qr[0])

    qc.cx(qr[1], qr[2])
    qc.p(-pi/2, qr[1])           # u1(-pi/2)
    qc.p(-pi, qr[0])             # u1(-pi)

    qc.h(qr[1])
    qc.h(qr[0])

    # Measure
    qc.measure(qr, cr)

    # Execute
    job = execute(qc, backend=backend, shots=shots)
    result = job.result()
    counts = result.get_counts()  # safe retrieval of counts for the single circuit

    # Safely accumulate counts for desired outcomes
    n0 += counts.get('1000', 0)
    n1 += counts.get('1100', 0)

    print("iteration", i, "counts:", counts)
    plot_histogram(counts)

# Avoid division by zero
if n1 == 0:
    print("n1 is zero, cannot compute ratio p = n0/n1")
else:
    p = n0 / n1
    print("n0 =", n0)
    print("n1 =", n1)
    print("p  =", p)
