from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

qr = QuantumRegister(2, "q")
cr = ClassicalRegister(2, "c")
circuit = QuantumCircuit(qr, cr)

circuit.h(qr[0])

# Optional: measure qubits
circuit.measure(qr, cr)

# Draw the circuit
print(circuit.draw())
# If matplotlib is installed, you can also use:
# circuit.draw(output='mpl')