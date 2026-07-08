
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

dag = circuit_to_dag(circuit)

# iterate over a static list because we'll modify the DAG inside the loop
for node in list(dag.topological_op_nodes()):
    if isinstance(node.op, ControlledGate):
        # create a new DAG with the same registers as the original DAG
        unctl_dag = DAGCircuit()
        for qreg in dag.qregs.values():
            unctl_dag.add_qreg(qreg)

        # node.op.num_ctrl_qubits tells how many leading qargs are controls
        base_qargs = node.qargs[node.op.num_ctrl_qubits:]

        # map the original DAGQubits to the corresponding DAGQubits in unctl_dag
        new_qargs = []
        for q in base_qargs:
            idx = dag.qubits.index(q)           # find index in original dag.qubits
            new_qargs.append(unctl_dag.qubits[idx])  # use the DAGQubit from new dag

        # apply the base (uncontrolled) gate to the new DAG using new_qargs
        unctl_dag.apply_operation_back(node.op.base_gate, new_qargs, node.op.params)

        # substitute the controlled node with the DAG representing the base gate
        dag.substitute_node_with_dag(node, unctl_dag)

print(dag_to_circuit(dag))
