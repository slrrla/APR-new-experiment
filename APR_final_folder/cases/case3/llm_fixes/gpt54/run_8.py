preparation_basis=PauliMeasurementBasis()


measurement_basis=PauliMeasurementBasis(),
preparation_basis=PauliMeasurementBasis(),


circ = QuantumCircuit(1,1)


circ = QuantumCircuit(1)


from qiskit import QuantumCircuit
from qiskit_experiments.library import ProcessTomography
from qiskit_experiments.library.tomography.basis.pauli_basis import (
    PauliMeasurementBasis,
    PauliPreparationBasis,
)
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime.fake_provider import FakeParisV2

# Backend
backend = AerSimulator.from_backend(FakeParisV2())

# Circuit under test: a 1-qubit X gate
circ = QuantumCircuit(1)
circ.x(0)

# Build process tomography experiment
# Use a PREPARATION basis for preparation_basis
try:
    # Newer qiskit-experiments API
    tomo = ProcessTomography(
        circuit=circ,
        measurement_basis=PauliMeasurementBasis(),
        measurement_indices=None,
        preparation_basis=PauliPreparationBasis(),
        preparation_indices=None,
        basis_indices=None,
        physical_qubits=None,
    )
except TypeError:
    # Older qiskit-experiments API
    tomo = ProcessTomography(
        circuit=circ,
        measurement_basis=PauliMeasurementBasis(),
        measurement_qubits=None,
        preparation_basis=PauliPreparationBasis(),
        preparation_qubits=None,
        basis_indices=None,
        qubits=None,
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


    preparation_basis=PauliMeasurementBasis()
    

    preparation_basis=PauliPreparationBasis()
    

  preparation_basis=Pauli6PreparationBasis()
  

  from qiskit_ibm_runtime.fake_provider import FakeParisV2