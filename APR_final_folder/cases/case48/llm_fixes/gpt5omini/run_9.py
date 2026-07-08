
from qiskit import transpile
# ... (other imports unchanged)

backend = FakeAlmaden()

# prepare and transpile the circuit for the target backend
circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

transpiled = transpile(circ, backend=backend)            # <- transpile to target backend
schedule = build_schedule(transpiled, backend, method="as_late_as_possible")

backend_sim = PulseSimulator()

# Assemble with the same backend used to create the schedule
qobj = assemble(schedule,
                backend=backend,              # <- use FakeAlmaden here, not backend_sim
                meas_level=1,
                meas_return='avg',
                shots=1)

fakealmaden_model = PulseSystemModel.from_backend(backend)
sim_result = backend_sim.run(qobj, fakealmaden_model).result()
