from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute, Aer

qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])
ghz.barrier(qr)

# Measure each qubit to its corresponding classical bit
for i in range(5):
    ghz.measure(qr[i], cr[i])

# Draw the circuit
print(ghz.draw(output='text'))

sim_backend = Aer.get_backend('statevector_simulator')
sim_result = execute(ghz, sim_backend).result()
print(sim_result.get_statevector())