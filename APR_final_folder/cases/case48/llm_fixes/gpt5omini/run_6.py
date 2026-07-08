qobj = assemble(schedule,
                backend=backend_sim,
                meas_level=1,
                meas_return='avg',
                shots=1)
fakealmaden_model = PulseSystemModel.from_backend(backend)
sim_result = backend_sim.run(qobj, fakealmaden_model).result()
