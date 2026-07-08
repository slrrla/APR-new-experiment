
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
qr = QuantumRegister(2)
cr = ClassicalRegister(2)
circuit = QuantumCircuit(qr, cr)
circuit.h(qr[0])      # use qr[0], not qr(0)
# optionally draw (requires matplotlib if using 'mpl' output)
circuit.draw(output='mpl')
