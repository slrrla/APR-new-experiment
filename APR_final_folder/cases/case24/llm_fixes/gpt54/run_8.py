circuit.h(qr(0))


TypeError: 'QuantumRegister' object is not callable


circuit.h(qr[0])


from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

qr = QuantumRegister(2, "q")
cr = ClassicalRegister(2, "c")
circuit = QuantumCircuit(qr, cr)

# Apply Hadamard to the first qubit
circuit.h(qr[0])

# Optional measurement
circuit.measure(qr, cr)

# Safe text drawing
print(circuit.draw())

# If matplotlib is installed, this also works:
# circuit.draw(output="mpl")