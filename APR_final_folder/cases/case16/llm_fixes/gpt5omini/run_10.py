
from qiskit import QuantumCircuit, Aer, execute

# build GHZ on 5 qubits (no measurements)
ghz = QuantumCircuit(5)
ghz.h(0)
ghz.cx(0,1)
ghz.cx(1,2)
ghz.cx(2,3)
ghz.cx(3,4)

# use Aer statevector simulator
backend = Aer.get_backend('statevector_simulator')
result = execute(ghz, backend).result()
statevec = result.get_statevector(0)  # or result.get_statevector(ghz) / index 0
print(statevec)
