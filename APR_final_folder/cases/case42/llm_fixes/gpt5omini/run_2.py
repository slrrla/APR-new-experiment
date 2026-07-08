
from qiskit import Aer, QuantumRegister, ClassicalRegister, QuantumCircuit, execute
from math import pi

backend = Aer.get_backend('qasm_simulator')
shots = 8192

# Initialize totals
n0 = 0
n1 = 0

for i in range(10):
    # Build a fresh circuit for each iteration
    qr = QuantumRegister(4, name="qr")
    cr = ClassicalRegister(4, name="cr")
    qc = QuantumCircuit(qr, cr, name="solve_linear_sys")

    # Prepare |b>
    qc.x(qr[2])

    # Phase estimation part
    qc.h(qr[0])
    qc.h(qr[1])
    qc.u1(pi, qr[0])
    qc.u1(pi/2, qr[1])
    qc.cx(qr[1], qr[2])

    # Inverse QFT (small two-qubit)
    qc.h(qr[0])
    qc.cu1(-pi/2, qr[0], qr[1])
    qc.h(qr[1])

    # R(lambda^-1) rotation (as in original)
    qc.x(qr[1])
    qc.cu3(pi/16, 0, 0, qr[0], qr[3])
    qc.cu3(pi/8, 0, 0, qr[1], qr[3])

    # Uncompute
    qc.x(qr[1])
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

    # Execute
    job = execute(qc, backend=backend, shots=shots)
    result = job.result()
    counts = result.get_counts(qc)

    # Safely accumulate counts for the bitstrings of interest
    n0 += counts.get('1000', 0)
    n1 += counts.get('1100', 0)

    # Print the counts for this run (optional)
    print(f"Iteration {i}: counts = {counts}")

# Final ratio with safety check
if n1 != 0:
    p = n0 / n1
else:
    p = None
    print("Warning: n1 is zero, ratio undefined.")

print("n0 =", n0)
print("n1 =", n1)
print("p =", p)
