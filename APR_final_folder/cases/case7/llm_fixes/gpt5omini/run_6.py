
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
for node in dag.topological_op_nodes():
    if isinstance(node.op, ControlledGate):
        num_ctrl = node.op.num_ctrl_qubits

        # create a new DAG and add the same registers (by name)
        unctl_dag = DAGCircuit()
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # map the original node.qargs -> Qubit objects owned by unctl_dag
        target_qargs = []
        for q in node.qargs[num_ctrl:]:
            # q.register.name and q.index identify the qubit slot
            reg_in_unctl = unctl_dag.qregs[q.register.name]
            target_qargs.append(reg_in_unctl[q.index])

        # apply the base (uncontrolled) gate to the mapped qubits
        unctl_dag.apply_operation_back(node.op.base_gate,
                                       target_qargs,
                                       node.op.params)

        print(dag_to_circuit(unctl_dag))
        dag.substitute_node_with_dag(node, unctl_dag)

print(dag_to_circuit(dag))
