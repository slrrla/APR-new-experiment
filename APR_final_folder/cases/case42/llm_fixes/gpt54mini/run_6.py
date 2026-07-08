from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute
from qiskit.visualization import plot_histogram
from math import pi

backend = Aer.get_backend("qasm_simulator")

def build_circuit():
    # 4 qubits: 0,1 for phase estimation/control, 2 for |b>, 3 for ancilla/rotation
    qr = QuantumRegister(4, name="qr")
    cr = ClassicalRegister(4, name="cr")
    qc = QuantumCircuit(qr, cr, name="solve_linear_sys")

    # Set the input |b> state
    qc.x(qr[2])

    # Phase estimation-like block
    qc.h(qr[0])
    qc.h(qr[1])
    qc.p(pi, qr[0])
    qc.p(pi / 2, qr[1])
    qc.cx(qr[1], qr[2])

    # Inverse Fourier transform
    qc.h(qr[0])
    qc.cp(-pi / 2, qr[0], qr[1])
    qc.h(qr[1])

    # R(lambda^-1) rotation on ancilla
    qc.x(qr[1])
    qc.cu(pi / 16, 0, 0, 0, qr[0], qr[3])
    qc.cu(pi / 8, 0, 0, 0, qr[1], qr[3])

    # Uncomputation
    qc.x(qr[1])
    qc.h(qr[1])
    qc.cp(pi / 2, qr[0], qr[1])
    qc.h(qr[0])

    qc.cx(qr[1], qr[2])
    qc.p(-pi / 2, qr[1])
    qc.p(-pi, qr[0])

    qc.h(qr[1])
    qc.h(qr[0])

    # Measure all qubits
    qc.measure(qr, cr)
    return qc

n0 = 0
n1 = 0

for i in range(10):
    qc = build_circuit()
    job = execute(qc, backend=backend, shots=8192)
    result = job.result()
    counts = result.get_counts(qc)

    # Safely accumulate counts
    n0 += counts.get("1000", 0)
    n1 += counts.get("1100", 0)

    print(f"Iteration {i+1}: {counts}")
    plot_histogram(counts)

    # Avoid division by zero
    if n1 != 0:
        p = n0 / n1
        print("n0 =", n0)
        print("n1 =", n1)
        print("p  =", p)
    else:
        print("n0 =", n0)
        print("n1 =", n1)
        print("p  = undefined (n1 is zero)")


  from qiskit_aer import Aer