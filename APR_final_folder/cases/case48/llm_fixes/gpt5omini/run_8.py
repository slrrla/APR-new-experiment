
from qiskit import transpile
from qiskit.compiler import schedule as build_schedule   # schedule lives in qiskit.compiler
from qiskit.test.mock import FakeAlmaden
from qiskit import QuantumCircuit, assemble
from qiskit.providers.aer import PulseSimulator
from qiskit.providers.aer.pulse import PulseSystemModel

# create mock backend and circuit
backend = FakeAlmaden()
circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

# transpile the circuit for the target backend first
transpiled = transpile(circ, backend=backend)

# build a scheduled circuit from the transpiled circuit
schedule = build_schedule(transpiled, backend=backend, method="as_late_as_possible")

# prepare simulator and qobj (assemble expects the simulator backend to obtain dt, config)
backend_sim = PulseSimulator()

qobj = assemble(schedule,
                backend=backend_sim,
                meas_level=1,
                meas_return='avg',
                shots=1)

# create the system model from the mock backend and run
fakealmaden_model = PulseSystemModel.from_backend(backend)
sim_result = backend_sim.run(qobj, fakealmaden_model).result()

print(sim_result)
