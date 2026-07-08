
from qiskit import QuantumCircuit, Aer, execute

# build GHZ on 5 qubits (no classical registers, no measure)
ghz = QuantumCircuit(5)
ghz.h(0)
ghz.cx(0,1)
ghz.cx(1,2)
ghz.cx(2,3)
ghz.cx(3,4)

# run on statevector simulator
backend = Aer.get_backend('statevector_simulator')
result = execute(ghz, backend).result()
state = result.get_statevector(ghz)   # or result.get_statevector() in some versions
print(state)
