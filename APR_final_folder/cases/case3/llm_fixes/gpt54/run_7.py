preparation_basis=PauliMeasurementBasis()


tomo.run(analysis=False, backend=backend)


tomo.run(analysis=True, backend=backend)


circ = QuantumCircuit(1,1)


from qiskit import QuantumCircuit
from qiskit_experiments.library import ProcessTomography
from qiskit_experiments.library.tomography.basis.pauli_basis import (
    PauliMeasurementBasis,
    PauliPreparationBasis,
)
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime.fake_provider import FakeParisV2 as FakeParis

# Backend
backend = AerSimulator.from_backend(FakeParis())

# Target process: X gate on 1 qubit
circ = QuantumCircuit(1)
circ.x(0)

# Process tomography
# Use a preparation basis for input states and a measurement basis for outputs
tomo = ProcessTomography(
    circuit=circ,
    measurement_basis=PauliMeasurementBasis(),
    preparation_basis=PauliPreparationBasis(),
)

print(f"There are {len(tomo.circuits())} circuits to run")

# Run without analysis
expdata_no_analysis = tomo.run(backend=backend, analysis=False).block_for_results()
print("Execution without analysis completed.")

# Run with analysis
expdata_with_analysis = tomo.run(backend=backend, analysis=True).block_for_results()
print("Execution with analysis completed.")

# Optional: inspect analysis results
for result in expdata_with_analysis.analysis_results():
    print(result.name, result.value)


tomo = ProcessTomography(
    circuit=circ,
    measurement_basis=PauliMeasurementBasis(),
    measurement_indices=None,
    preparation_basis=PauliPreparationBasis(),
    preparation_indices=None,
    basis_indices=None,
    physical_qubits=None,
)