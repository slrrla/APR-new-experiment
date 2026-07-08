from qiskit import *
from qiskit.visualization import *
from math import pi 

backend = Aer.get_backend('qasm_simulator')
# create Quantum Register called "qr" with 4 qubits
qr = QuantumRegister(4, name="qr")
# create Classical Register called "cr" with 4 bits
cr = ClassicalRegister(4, name="cr")
# Creating Quantum Circuit called "qc" involving your Quantum Register "qr"
# and your Classical Register "cr"
qc = QuantumCircuit(qr, cr, name="solve_linear_sys")        

# Initialize times that we get the result vector 
n0 = 0
n1 = 0

for i in range(10):
    # Reset the circuit
    qc.clear()  # Clear the circuit to start fresh for each iteration

    #Set the input |b> state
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

    # R（lamda^-1） Rotation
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

    # To measure the whole quantum register
    qc.measure(qr[0], cr[0])
    qc.measure(qr[1], cr[1])
    qc.measure(qr[2], cr[2])
    qc.measure(qr[3], cr[3])

    job = execute(qc, backend=backend, shots=8192)
    result = job.result()

    # Get the sum of all results
    counts = result.get_counts()
    n0 += counts.get('1000', 0)  # Use .get to avoid KeyError
    n1 += counts.get('1100', 0)

    # print the result
    print(result)
    plot_histogram(counts)

    # calculate the scale of the elements in result vector and print it.
    if n1 != 0:  # To avoid division by zero
        p = n0 / n1
        print(f"n0: {n0}, n1: {n1}, p: {p}")
    else:
        print(f"n0: {n0}, n1: {n1}, p: Undefined (division by zero)")