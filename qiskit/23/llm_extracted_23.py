from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

qr = QuantumRegister(2)
cr = ClassicalRegister(2)

Qc = QuantumCircuit(qr, cr)

print('This is the initial state')
try:
    print(Qc.draw(output='mpl'))
except Exception as e:
    print("Error drawing circuit:", e)

print('')