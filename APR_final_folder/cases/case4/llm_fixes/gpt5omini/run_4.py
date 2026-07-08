
from qiskit import Aer, QuantumCircuit, transpile
from qiskit.circuit.library.arithmetic.adders.cdkm_ripple_carry_adder import CDKMRippleCarryAdder

n = 8
# build the adder template
adder = CDKMRippleCarryAdder(n)

# prepare 8-qubit input circuits
p = QuantumCircuit(n)
p.x(0)
q = QuantumCircuit(n)
q.x(0)

# determine how to map the two n-qubit operands into the adder
total_qubits = adder.num_qubits
if total_qubits == 2 * n + 1:
    # layout: carry at position 0, then A bits [1..n], then B bits [n+1..2*n]
    a_map = list(range(1, 1 + n))
    b_map = list(range(1 + n, 1 + 2 * n))
elif total_qubits == 2 * n:
    # layout: A bits [0..n-1], B bits [n..2*n-1]
    a_map = list(range(0, n))
    b_map = list(range(n, 2 * n))
else:
    raise RuntimeError(f"Unexpected adder size: {total_qubits} for n={n}")

# compose inputs into a full circuit and then append the adder
full = QuantumCircuit(total_qubits)
# place p and q in front (initialization) so they feed into the adder
full.compose(p, qubits=a_map, inplace=True, front=True)
full.compose(q, qubits=b_map, inplace=True, front=True)
# now append the adder template (non-front, so it acts after the initializations)
full.compose(adder, inplace=True)

# run on Aer statevector simulator (modern name)
backend = Aer.get_backend('aer_simulator')  # if your Aer supports 'aer_simulator_statevector' you can use that
tqc = transpile(full, backend)
job = backend.run(tqc)
result = job.result()
statevec = result.get_statevector()
print("Statevector length:", len(statevec))
