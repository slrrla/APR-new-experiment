
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

qr = QuantumRegister(2)
cr = ClassicalRegister(2)
circuit = QuantumCircuit(qr, cr)

circuit.h(qr[0])            # use square-bracket indexing to select the first qubit
circuit.draw(output='mpl')  # draw after adding gates so the gate appears in the diagram
