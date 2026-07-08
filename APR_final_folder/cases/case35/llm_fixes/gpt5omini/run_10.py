# only include qubits used in meas_calibs; ensure unique physical indices
layout = { qreg[0]: 12,
           qreg[1]: 11,
           qreg[2]: 13 }

meas_calibs, state_labels = complete_meas_cal(qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal')

# transpile using the valid, one-to-one layout
meas_calibs_t = qk.compiler.transpile(meas_calibs, initial_layout=layout)

# then execute the transpiled circuits (do NOT pass initial_layout again to execute)
# result = qk.execute(meas_calibs_t, backend=backend, shots=..., optimization_level=...)
