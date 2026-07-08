
from math import pi
from qiskit import Aer, execute, QuantumRegister, ClassicalRegister, QuantumCircuit

backend = Aer.get_backend('qasm_simulator')

n0 = 0
n1 = 0

for i in range(10):
    # build a fresh circuit each iteration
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

    # Inverse QFT (two qubit example)
    qc.h(qr[0])
    qc.cu1(-pi/2, qr[0], qr[1])
    qc.h(qr[1])

    # R(lambda^-1) rotation (original gates retained)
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

    job = execute(qc, backend=backend, shots=8192)
    result = job.result()

    # Safely get counts for this circuit
    counts = result.get_counts(qc)

    # Use .get to avoid KeyError if a bitstring doesn't appear
    n0 += counts.get('1000', 0)
    n1 += counts.get('1100', 0)

    # optional: print the counts for this run
    print(f"Iteration {i}: counts = {counts}")
    # optional: plot histogram if desired (requires plotting backend)

    # compute and print aggregated ratio safely
    p = (n0 / n1) if n1 != 0 else float('inf')
    print("n0 =", n0)
    print("n1 =", n1)
    print("p  =", p)
