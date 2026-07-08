from qiskit.transpiler import PassManager, InstructionDurations
from qiskit.transpiler.passes import ALAPSchedule, DynamicalDecoupling
from qiskit.circuit.library import XGate
from qiskit import QuantumCircuit, transpile, execute, IBMQ

IBMQ.load_account()
provider = IBMQ.get_provider(hub='ibm-q-internal', group='performance', project='demos')
realbackend = provider.get_backend('ibmq_mumbai')

circ = QuantumCircuit(4)
circ.cx(0, 1)
circ.cx(2, 3)
circ.h(0)  # keep or remove as needed
circ.cx(1, 2)
circ.measure_all()

# do NOT schedule here in transpile
circ_t = transpile(circ, backend=realbackend)

dd_sequence = [XGate()] * 2
durations = InstructionDurations.from_backend(realbackend)
pm = PassManager([
    ALAPSchedule(durations),
    DynamicalDecoupling(durations, dd_sequence, qubits=None, spacing=None)
])
circ_with_dd = pm.run(circ_t)

job = execute(circ_with_dd, realbackend, shots=10)
