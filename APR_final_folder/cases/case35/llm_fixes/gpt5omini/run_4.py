# option A: execute already-transpiled circuits
qk.execute(transpiled_calibs, backend)

# option B: let execute transpile by passing a backend and the valid layout
qk.execute(meas_calibs, backend=backend, initial_layout=layout)
