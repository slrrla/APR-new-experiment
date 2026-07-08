from qiskit import QuantumCircuit, transpile, IBMQ
from qiskit.transpiler import PassManager, InstructionDurations
from qiskit.transpiler.passes import ALAPSchedule, DynamicalDecoupling
from qiskit.circuit.library import XGate

IBMQ.load_account()
provider = IBMQ.get_provider(hub='ibm-q-internal', group='performance', project='demos')
realbackend = provider.get_backend('ibmq_mumbai')

circ = QuantumCircuit(4)
circ.cx(0, 1)
circ.cx(2, 3)
circ.h(0)
circ.cx(1, 2)
circ.measure_all()

# Do not schedule here
circ_t = transpile(circ, backend=realbackend)

durations = InstructionDurations.from_backend(realbackend)
dd_sequence = [XGate(), XGate()]

pm = PassManager([
    ALAPSchedule(durations),
    DynamicalDecoupling(durations, dd_sequence)
])

scheduled_dd_circ = pm.run(circ_t)

job = realbackend.run(scheduled_dd_circ, shots=10)
