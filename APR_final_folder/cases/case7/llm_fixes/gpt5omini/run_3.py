
from qiskit import QuantumRegister, QuantumCircuit
from qiskit.converters import dag_to_circuit, circuit_to_dag
from qiskit.circuit import ControlledGate
from qiskit.dagcircuit import DAGCircuit

qr = QuantumRegister(4, 'qr')
ghz_circuit = QuantumCircuit(3, name='ghz')
ghz_circuit.h(0)
ghz_circuit.cx(0, 1)
ghz_circuit.cx(1, 2)
ghz = ghz_circuit.to_gate()
cghz = ghz.control(1)
circuit = QuantumCircuit(qr)
circuit.append(cghz, [3, 1, 0, 2])

print(circuit)

dag = circuit_to_dag(circuit)
for node in list(dag.topological_op_nodes()):
    # use a robust check: either isinstance ControlledGate or check num_ctrl_qubits
    num_ctrl = getattr(node.op, 'num_ctrl_qubits', 0)
    if num_ctrl > 0:
        # create a fresh DAG for the un-controlled (base) operation
        unctl_dag = DAGCircuit()
        # add the same qregs to the new dag (these are QuantumRegister objects)
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # map qargs that belong to the original dag into (QuantumRegister, index) pairs
        # (these refer to the same QuantumRegister objects that were added above)
        target_qargs = [(qarg.register, qarg.index)
                        for qarg in node.qargs[num_ctrl:]]

        # apply the base_gate to the target qubits in the new DAG
        unctl_dag.apply_operation_back(node.op.base_gate, target_qargs, node.op.params)

        print(dag_to_circuit(unctl_dag))
        dag.substitute_node_with_dag(node, unctl_dag)

print(dag_to_circuit(dag))
