from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

qr = QuantumRegister(2)
cr = ClassicalRegister(2)
Qc = QuantumCircuit(qr, cr)

print('This is the initial state')
print(Qc.draw(output='text'))   # use text drawer for terminal output
print('')
