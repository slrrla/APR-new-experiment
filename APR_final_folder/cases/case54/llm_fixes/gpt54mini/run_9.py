from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

sim = AerSimulator(method='statevector')

circ = QuantumCircuit(3)
circ.h([0, 1, 2])   # prepares |+++>
circ.save_statevector()

result = sim.run(circ).result()
sv = result.get_statevector(circ)

print(sv)


from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

sim = AerSimulator(method='statevector')

plus = [1 / 2**0.5, 1 / 2**0.5]
state = [a*b*c for a in plus for b in plus for c in plus]

circ = QuantumCircuit(3)
circ.initialize(state)
circ.save_statevector()

result = sim.run(circ).result()
sv = result.get_statevector(circ)

print(sv)