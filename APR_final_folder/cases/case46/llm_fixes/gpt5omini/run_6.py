
from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

qr = QuantumRegister(5, 'qr')
# No classical register and no measurements for statevector simulation
ghz = QuantumCircuit(qr)

ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])

# simulate statevector (no measurements)
backend = Aer.get_backend('statevector_simulator')
result = execute(ghz, backend).result()

# get_statevector may accept the circuit or index depending on Qiskit version;
# this form is broadly compatible:
statevec = result.get_statevector(ghz)
print(statevec)
