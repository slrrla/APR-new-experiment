
from qiskit import QuantumCircuit, Aer, execute

# build GHZ on 5 qubits (no classical register / measurement)
ghz = QuantumCircuit(5)
ghz.h(0)
ghz.cx(0,1)
ghz.cx(1,2)
ghz.cx(2,3)
ghz.cx(3,4)
print(ghz.draw())

# simulate statevector
backend = Aer.get_backend('statevector_simulator')
result = execute(ghz, backend).result()
statevec = result.get_statevector()
print(statevec)
