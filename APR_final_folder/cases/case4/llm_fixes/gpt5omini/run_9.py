
from qiskit import QuantumCircuit, transpile
from qiskit.circuit.library.arithmetic.adders import CDKMRippleCarryAdder
from qiskit_aer import AerSimulator

# build operand circuits
p = QuantumCircuit(8, name='p')
p.x(0)
q = QuantumCircuit(8, name='q')
q.x(0)

# build the adder
adder = CDKMRippleCarryAdder(8)

# try to find the 'a' and 'b' registers inside the adder; fallback to index ranges if not present
a_reg = next((r for r in adder.qregs if r.name == 'a' or r.name.startswith('a')), None)
b_reg = next((r for r in adder.qregs if r.name == 'b' or r.name.startswith('b')), None)

if a_reg is not None and b_reg is not None:
    a_qubits = a_reg    # register object can be passed to compose
    b_qubits = b_reg
else:
    # Fallback: CDKM adder usually uses layout [cin, a[0..n-1], b[0..n-1]]
    n = 8
    # zero-based indices for adder.qubits
    a_qubits = list(range(1, 1 + n))           # a located after carry
    b_qubits = list(range(1 + n, 1 + 2 * n))   # b located after a

# compose operand circuits into the adder (front=True inserts p/q before adder's gates)
adder.compose(p, a_qubits, inplace=True, front=True)
adder.compose(q, b_qubits, inplace=True, front=True)

# run statevector simulation (use AerSimulator for modern qiskit-aer)
sim = AerSimulator(method='statevector')
tcirc = transpile(adder, sim)
job = sim.run(tcirc)
result = job.result()
statevector = result.get_statevector(tcirc)

print("Statevector length:", len(statevector))
# inspect or use `statevector` as needed
