
from qiskit import QuantumCircuit
from qiskit.circuit.library import CDKMRippleCarryAdder
from qiskit.providers.aer import AerSimulator

n = 8

# small operand circuits (each n qubits)
p = QuantumCircuit(n, name='p')
p.x(0)   # prepare a value in register p
q = QuantumCircuit(n, name='q')
q.x(0)   # prepare a value in register q

# create adder circuit for n-bit addition (typically needs 2*n + 1 wires)
adder = CDKMRippleCarryAdder(n)

# build main circuit with wires: carry (0), a-register (1..n), b-register (n+1..2*n)
main = QuantumCircuit(2 * n + 1)

# compose operand circuits into the appropriate slices (0-based indices)
main.compose(p, qubits=list(range(1, n + 1)), inplace=True)           # a-register on wires 1..n
main.compose(q, qubits=list(range(n + 1, 2 * n + 1)), inplace=True)   # b-register on wires n+1..2n

# compose the adder onto the whole range [0 .. 2*n]
main.compose(adder, qubits=list(range(0, 2 * n + 1)), inplace=True)

# simulate with AerSimulator (statevector method by default)
sim = AerSimulator()
job = sim.run(main)
result = job.result()
statevector = result.get_statevector()

print(statevector)
