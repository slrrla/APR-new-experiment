
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute
from qiskit.visualization import plot_histogram
from math import pi

backend = Aer.get_backend('qasm_simulator')

n0 = 0
n1 = 0

for i in range(10):
    # create fresh registers and circuit each iteration
    qr = QuantumRegister(4, name="qr")
    cr = ClassicalRegister(4, name="cr")
    qc = QuantumCircuit(qr, cr, name="solve_linear_sys")

    # Set the input |b> state
    qc.x(qr[2])

    # Phase estimation circuit
    qc.h(qr[0])
    qc.h(qr[1])
    qc.u1(pi, qr[0])
    qc.u1(pi/2, qr[1])
    qc.cx(qr[1], qr[2])

    # Quantum inverse Fourier transform (on qubits 0 and 1)
    qc.h(qr[0])
    qc.cu1(-pi/2, qr[0], qr[1])
    qc.h(qr[1])

    # R(lambda^-1) rotation (controlled rotations to ancilla qubit 3)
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

    # Measure all qubits into corresponding classical bits
    qc.measure(qr, cr)

    # Execute
    job = execute(qc, backend=backend, shots=8192)
    result = job.result()
    counts = result.get_counts(qc)  # correct API

    # Safely accumulate the two bitstring counts (use .get to avoid KeyError)
    n0 += counts.get('1000', 0)
    n1 += counts.get('1100', 0)

    # Print/visualize the results per iteration
    print(counts)
    plot_histogram(counts)

# Final ratio (guard against division by zero)
p = (n0 / n1) if n1 != 0 else float('inf')
print("n0 =", n0)
print("n1 =", n1)
print("p  =", p)
