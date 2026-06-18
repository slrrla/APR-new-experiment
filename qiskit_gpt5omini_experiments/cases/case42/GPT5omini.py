from qiskit import Aer, execute, QuantumCircuit
from qiskit.visualization import plot_histogram
from math import pi

backend = Aer.get_backend('qasm_simulator')

n0 = 0
n1 = 0
shots = 8192

for i in range(10):
    # Create a fresh circuit each iteration
    qc = QuantumCircuit(4, 4, name="solve_linear_sys")

    # Set the input |b> state
    qc.x(2)

    # Phase estimation / eigenvalue encoding (as in original)
    qc.h(0)
    qc.h(1)
    qc.u1(pi, 0)
    qc.u1(pi/2, 1)
    qc.cx(1, 2)

    # Quantum inverse Fourier transform (as in original)
    qc.h(0)
    qc.cu1(-pi/2, 0, 1)
    qc.h(1)

    # R(lambda^-1) Rotation
    qc.x(1)
    qc.cu3(pi/16, 0, 0, 0, 3)   # controlled u3(control, target) using indices
    qc.cu3(pi/8, 0, 0, 1, 3)

    # Uncomputation
    qc.x(1)
    qc.h(1)
    qc.cu1(pi/2, 0, 1)
    qc.h(0)

    qc.cx(1, 2)
    qc.u1(-pi/2, 1)
    qc.u1(-pi, 0)

    qc.h(1)
    qc.h(0)

    # Measure all qubits into classical bits
    qc.measure(range(4), range(4))

    # Execute
    job = execute(qc, backend=backend, shots=shots)
    result = job.result()

    # Get counts safely (use counts.get to avoid KeyError if an outcome is absent)
    counts = result.get_counts(qc)
    n0 += counts.get('1000', 0)
    n1 += counts.get('1100', 0)

    # Optional: display counts for this iteration
    print(f"Iteration {i}: counts = {counts}")
    plot_histogram(counts)

# After all runs, compute ratio safely
if n1 == 0:
    print("n1 is zero — cannot compute ratio (n0 / n1).")
else:
    p = n0 / n1
    print("n0 =", n0)
    print("n1 =", n1)
    print("n0 / n1 =", p)
