from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')         # keep if you plan to measure later
ghz = QuantumCircuit(qr, cr)

ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])
# do NOT measure if you want the statevector
# ghz.barrier(qr)
# ghz.measure(qr, cr)

backend = Aer.get_backend('statevector_simulator')   # or use AerSimulator
result = execute(ghz, backend).result()
state = result.get_statevector(0)    # or result.get_statevector(ghz)
print(state)
