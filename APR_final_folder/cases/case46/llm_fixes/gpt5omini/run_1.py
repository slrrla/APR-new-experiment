
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])
ghz.barrier(qr)
# remove ghz.measure(qr, cr) for statevector simulation

print(ghz.draw())

sim_backend = Aer.get_backend('statevector_simulator')
sim_result = execute(ghz, sim_backend).result()
# Depending on Qiskit version, either supply the circuit or the experiment index:
try:
    statevec = sim_result.get_statevector(ghz)
except Exception:
    statevec = sim_result.get_statevector(0)
print(statevec)
