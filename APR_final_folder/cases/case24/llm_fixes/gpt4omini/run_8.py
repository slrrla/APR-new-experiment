import qiskit
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

qr = QuantumRegister(2)
cr = ClassicalRegister(2)
circuit = QuantumCircuit(qr, cr)

circuit.h(qr[0])  # Corrected indexing
circuit.measure(qr, cr)  # Optional: Measure the qubits if needed
circuit.draw(output='mpl')