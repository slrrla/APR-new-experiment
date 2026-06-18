from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

n = 3

# Circuit for statevector: no measurements or classical registers
circ_state = QuantumCircuit(n)
circ_state.reset(range(n))
circ_state.x(0)
circ_state.x(1)
circ_state.ccx(0, 1, 2)

# Circuit for counts: same gates + measurements into classical bits
circ_counts = QuantumCircuit(n, n)
circ_counts.reset(range(n))
circ_counts.x(0)
circ_counts.x(1)
circ_counts.ccx(0, 1, 2)
circ_counts.barrier()
circ_counts.measure(range(n), range(n))

# Use the modern Aer simulator
sim = AerSimulator()

# Get statevector (run circuit without measurement)
job_sv = sim.run(transpile(circ_state, sim))
result_sv = job_sv.result()
statevector = result_sv.get_statevector()
print("Statevector:", statevector)

# Get counts (run circuit with measurement)
job_qasm = sim.run(transpile(circ_counts, sim), shots=1024)
result_qasm = job_qasm.result()
counts = result_qasm.get_counts()
print("Counts:", counts)

# If you need to save a text record
with open('result.txt', 'a') as f:
    print(f'{counts} - {statevector}', file=f)
