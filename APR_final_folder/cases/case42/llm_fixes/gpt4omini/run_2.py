from qiskit import *
from qiskit.visualization import plot_histogram
from math import pi 

# Set up the backend
backend = Aer.get_backend('qasm_simulator')

# Create Quantum Register called "qr" with 4 qubits
qr = QuantumRegister(4, name="qr")
# Create Classical Register called "cr" with 4 bits
cr = ClassicalRegister(4, name="cr")
# Create Quantum Circuit called "qc"
qc = QuantumCircuit(qr, cr, name="solve_linear_sys")        

# Initialize times that we get the result vector 
n0 = 0
n1 = 0

for i in range(10):
    # Reset the quantum circuit for each iteration
    qc = QuantumCircuit(qr, cr)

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

    # Measure the quantum register
    qc.measure(qr[0], cr[0])
    qc.measure(qr[1], cr[1])
    qc.measure(qr[2], cr[2])
    qc.measure(qr[3], cr[3])

    # Execute the circuit
    job = execute(qc, backend=backend, shots=8192)
    result = job.result()

    # Get the counts from the result
    counts = result.get_counts(qc)

    # Update n0 and n1 based on the counts
    n0 += counts.get('1000', 0)
    n1 += counts.get('1100', 0)

    # Print the result
    print(counts)
    plot_histogram(counts)

    # Calculate the scale of the elements in result vector and print it
    if n1 > 0:  # Avoid division by zero
        p = n0 / n1
        print(n0)
        print(n1)
        print(p)