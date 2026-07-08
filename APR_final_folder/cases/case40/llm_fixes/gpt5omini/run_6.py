
from qiskit import QuantumCircuit, transpile, assemble, Aer
from qiskit.visualization import array_to_latex

# Build circuit: qubit0 = |0>, qubit1 = |1>
qc = QuantumCircuit(2)
qc.x(1)            # prepare |1> on qubit 1; leave qubit 0 as |0>
qc.h(0)
qc.h(1)
qc.cx(0, 1)
qc.h(0)
qc.h(1)

# Try older Aer unitary simulator, fall back to AerSimulator(method='unitary')
try:
    backend = Aer.get_backend('unitary_simulator')
    qobj = assemble(qc)
    unitary = backend.run(qobj).result().get_unitary()
except Exception:
    # Newer Aer uses AerSimulator with method='unitary'
    from qiskit.providers.aer import AerSimulator
    sim = AerSimulator(method='unitary')
    tcirc = transpile(qc, sim)
    unitary = sim.run(tcirc).result().get_unitary()

array_to_latex(unitary, pretext="\\text{Circuit = }\\;")
