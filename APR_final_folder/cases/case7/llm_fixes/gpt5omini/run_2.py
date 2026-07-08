
from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.dagcircuit import DAGCircuit

# build a 3-qubit GHZ gate and make it controlled
qr = QuantumRegister(4, 'qr')
ghz_circuit = QuantumCircuit(3, name='ghz')
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)
ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)

# main circuit (4 qubits)
circuit = QuantumCircuit(qr)
# append controlled-ghz: control is qr[3], targets are qr[1],qr[0],qr[2]
circuit.append(cghz, [3, 1, 0, 2])

print("Original circuit:")
print(circuit)

# convert to DAG
dag = circuit_to_dag(circuit)

# iterate and replace controlled gate nodes with their base_gate application
for node in list(dag.topological_op_nodes()):
    # robust detection: check if operation has control qubits
    num_ctrl = getattr(node.op, 'num_ctrl_qubits', 0)
    if num_ctrl and getattr(node.op, 'base_gate', None) is not None:
        # target qubits (skip controls at the beginning of node.qargs)
        target_qargs = node.qargs[num_ctrl:]
        # create a new small dag with same registers and add the base gate applied to the targets
        unctl_dag = DAGCircuit()
        # copy quantum registers from the original dag
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)
        # copy classical registers if any (safer)
        for creg in dag.cregs.values():
            unctl_dag.add_creg(creg)

        # apply the underlying base gate to the target qubits (preserve params)
        base_gate = node.op.base_gate
        params = getattr(node.op, 'params', [])
        unctl_dag.apply_operation_back(base_gate, target_qargs, params)

        # substitute the controlled-gate node with the un-controlled base-gate dag
        dag.substitute_node_with_dag(node, unctl_dag)

print("Rewritten circuit (controlled gates replaced by base gates):")
print(dag_to_circuit(dag))
