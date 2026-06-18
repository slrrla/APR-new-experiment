from qiskit import *
from qiskit.visualization import *
from math import pi 

backend = Aer.get_backend('qasm_simulator')

# create Quantum Register called "qr" with 4 qubits
qr = QuantumRegister(4, name="qr")
# create Classical Register called "cr" with 4 bits
cr = ClassicalRegister(4, name="cr")
# Creating Quantum Circuit called "qc"
qc = QuantumCircuit(qr, cr, name="solve_linear_sys")        

# Initialize counts
n0 = 0
n1 = 0

for i in range(10):
    # Reset the circuit state
    qc.clear()

    # Set the input |b> state
    qc.x(qr[2])

    # Set the phase estimation circuit
    qc.h(qr[0])
    qc.h(qr[1]) 
    qc.u1(pi, qr[0])
    qc.u1(pi/2, qr[1])
    qc.cx(qr[1], qr[2])

    # The quantum inverse Fourier transform 
    qc.h(qr[0])
    qc.cu1(-pi/2, qr[0], qr[1])
    qc.h(qr[1])

    # R (lambda^-1) Rotation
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

    # To measure the entire quantum register
    qc.measure(qr, cr)

    job = execute(qc, backend=backend, shots=8192)
    result = job.result()

    counts = result.get_counts(qc)

    # Safely retrieve counts for specific outcomes
    n0 += counts.get('1000', 0)
    n1 += counts.get('1100', 0)

    # Print results
    print(f"Iteration {i + 1}, Counts: {counts}")
    plot_histogram(counts)

# After the loop, calculate the proportion p
if n1 > 0:  # Prevent division by zero
    p = n0 / n1
else:
    p = 0  # Handle the case where n1 is zero
print(n0)
print(n1)
print(p)
