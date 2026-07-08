
from qiskit import Aer, execute, QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit.visualization import plot_histogram
from math import pi

backend = Aer.get_backend('qasm_simulator')

n0 = 0
n1 = 0

for i in range(10):
    # Build a fresh circuit each iteration
    qr = QuantumRegister(4, name="qr")
    cr = ClassicalRegister(4, name="cr")
    qc = QuantumCircuit(qr, cr, name="solve_linear_sys")

    # Set the input |b> state
    qc.x(qr[2])

    # Phase estimation (as in original)
    qc.h(qr[0])
    qc.h(qr[1])
    # u1 -> use p (phase) gate (u1 is equivalent to p)
    qc.p(pi, qr[0])
    qc.p(pi/2, qr[1])
    qc.cx(qr[1], qr[2])

    # Inverse QFT (two qubit)
    qc.h(qr[0])
    # controlled-u1 -> use cp (controlled phase)
    qc.cp(-pi/2, qr[0], qr[1])
    qc.h(qr[1])

    # R(lambda^-1) rotation (controlled rotations)
    qc.x(qr[1])
    # cu3 -> use cu (controlled U) if available; adjust if your Qiskit version uses cu3
    qc.cu(pi/16, 0, 0, qr[0], qr[3])
    qc.cu(pi/8, 0, 0, qr[1], qr[3])

    # Uncompute
    qc.x(qr[1])
    qc.h(qr[1])
    qc.cp(pi/2, qr[0], qr[1])
    qc.h(qr[0])

    qc.cx(qr[1], qr[2])
    qc.p(-pi/2, qr[1])
    qc.p(-pi, qr[0])

    qc.h(qr[1])
    qc.h(qr[0])

    # Measure
    qc.measure(qr, cr)

    # Execute
    job = execute(qc, backend=backend, shots=8192)
    result = job.result()

    # Safely get counts (use the circuit object to match the job)
    counts = result.get_counts(qc)
    # Use .get to avoid KeyError if a bitstring is absent
    n0 += counts.get('1000', 0)
    n1 += counts.get('1100', 0)

    # Output and histogram for this iteration
    print("Iteration", i, "counts:", counts)
    try:
        plot_histogram(counts)
    except Exception:
        # plotting may depend on environment; ignore if non-interactive
        pass

# Final ratio (guard division by zero)
if n1 == 0:
    print("n1 is zero; cannot compute ratio p = n0/n1")
else:
    p = n0 / n1
    print("n0 =", n0)
    print("n1 =", n1)
    print("p =", p)
