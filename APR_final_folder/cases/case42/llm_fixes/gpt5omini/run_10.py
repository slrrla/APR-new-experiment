
from qiskit import Aer, QuantumCircuit, execute
from qiskit.visualization import plot_histogram
from math import pi

backend = Aer.get_backend('qasm_simulator')

n0 = 0
n1 = 0
shots = 8192

for i in range(10):
    # build a fresh circuit each iteration
    qc = QuantumCircuit(4, 4, name="solve_linear_sys")

    # Set the input |b> state
    qc.x(2)

    # Phase estimation-ish circuit
    qc.h(0)
    qc.h(1)
    qc.p(pi, 0)          # single-qubit phase (equivalent to u1)
    qc.p(pi/2, 1)
    qc.cx(1, 2)

    # (Inverse) Quantum Fourier transform on qubits 0 and 1
    qc.h(0)
    qc.cp(-pi/2, 0, 1)   # controlled-phase (cp replaces cu1)
    qc.h(1)

    # R(lambda^-1) controlled rotations: use controlled-RY (cry) instead of cu3
    qc.x(1)
    qc.cry(pi/16, 0, 3)
    qc.cry(pi/8, 1, 3)

    # Uncompute phase estimation
    qc.x(1)
    qc.h(1)
    qc.cp(pi/2, 0, 1)
    qc.h(0)

    qc.cx(1, 2)
    qc.p(-pi/2, 1)
    qc.p(-pi, 0)

    qc.h(1)
    qc.h(0)

    # Measure all qubits to all classical bits
    qc.measure([0, 1, 2, 3], [0, 1, 2, 3])

    job = execute(qc, backend=backend, shots=shots)
    result = job.result()

    # get_counts with the circuit object; use safe .get on dict
    counts = result.get_counts(qc)
    n0 += counts.get('1000', 0)
    n1 += counts.get('1100', 0)

    print("counts (iteration {}):".format(i), counts)
    plot_histogram(counts)

# compute ratio safely
p = n0 / n1 if n1 != 0 else float('inf')
print("n0 =", n0)
print("n1 =", n1)
print("p =", p)
