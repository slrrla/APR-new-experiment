import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

qreg = qk.QuantumRegister(7)
layout = {qreg[0]: 12, 
          qreg[1]: 11,
          qreg[2]: 13, 
          qreg[3]: 17, 
          qreg[4]: 14, 
          qreg[5]: 12, 
          qreg[6]: 6}

########## error mitigation ##########

meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal') 
print(meas_calibs[0])

# Correcting the initial layout to match qubit indices used in meas_calibs
corrected_layout = {0: layout[qreg[0]], 
                    1: layout[qreg[1]], 
                    2: layout[qreg[2]]}

qk.compiler.transpile(meas_calibs, initial_layout=corrected_layout)