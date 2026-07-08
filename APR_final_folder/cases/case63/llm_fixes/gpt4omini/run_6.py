from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit import execute, Aer

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")
ref = QuantumCircuit(qr, cr0, cr1)

# Apply an X gate to the qubit
ref.x(qr[0])

# Measure the qubit into cr1
ref.measure(qr[0], cr1[0])

# Now apply a conditional X gate based on the first bit of cr1
ref.x(qr[0]).c_if(cr1, 1)

# Measure the qubit into cr0
ref.measure(qr[0], cr0[0])

# Execute the circuit
backend = Aer.get_backend('qasm_simulator')
counts = execute(ref, backend).result().get_counts()
print(counts)