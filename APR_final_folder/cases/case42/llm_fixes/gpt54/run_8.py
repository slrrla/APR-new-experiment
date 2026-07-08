from math import pi

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit.visualization import plot_histogram
from qiskit_aer import Aer


backend = Aer.get_backend("qasm_simulator")

# Initialize totals
n0 = 0
n1 = 0
shots = 8192

for i in range(10):
    # Recreate the circuit each iteration so instructions do not accumulate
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
    qc.cp(-pi / 2, qr[0], qr[1])   # old: cu1(-pi/2, qr[0], qr[1])
    qc.h(qr[1])

    # Controlled rotation
    qc.x(qr[1])
    qc.cu(pi / 16, 0, 0, 0, qr[0], qr[3])  # old: cu3(pi/16, 0, 0, qr[0], qr[3])
    qc.cu(pi / 8, 0, 0, 0, qr[1], qr[3])   # old: cu3(pi/8, 0, 0, qr[1], qr[3])

    # Uncomputation
    qc.x(qr[1])
    qc.h(qr[1])
    qc.cp(pi / 2, qr[0], qr[1])    # old: cu1(pi/2, qr[0], qr[1])
    qc.h(qr[0])

    qc.cx(qr[1], qr[2])
    qc.p(-pi / 2, qr[1])           # old: u1(-pi/2, qr[1])
    qc.p(-pi, qr[0])               # old: u1(-pi, qr[0])

    qc.h(qr[1])
    qc.h(qr[0])

    # Measure all qubits
    qc.measure(qr, cr)

    # Transpile and run
    tqc = transpile(qc, backend)
    job = backend.run(tqc, shots=shots)
    result = job.result()

    counts = result.get_counts(tqc)

    # Safely accumulate counts
    n0 += counts.get("1000", 0)
    n1 += counts.get("1100", 0)

    print(f"Iteration {i + 1}: {counts}")
    plot_histogram(counts)

    # Avoid division by zero
    if n1 != 0:
        p = n0 / n1
    else:
        p = float("inf")

    print("n0 =", n0)
    print("n1 =", n1)
    print("p  =", p)


    from qiskit_aer import Aer
    

    tqc = transpile(qc, backend)
    job = backend.run(tqc, shots=...)