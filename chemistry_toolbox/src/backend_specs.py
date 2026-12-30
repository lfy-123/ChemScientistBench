"""Static BackendSpec declarations for all executable providers."""

from __future__ import annotations

from .models import BackendSpec
from .gaussian_contract import GAUSSIAN_EXCITED_FUNCTIONALS
from .parameter_specs import (
    fixed_parameter_specs_for_backend,
    parameter_specs_for_backend,
)


def _backend(
    backend_id: str,
    display_name: str,
    runtime: str,
    capabilities: tuple[str, ...],
    description: str,
    *,
    modules: tuple[str, ...] = (),
    executables: tuple[str, ...] = (),
    environment: tuple[str, ...] = (),
    conda: tuple[str, ...] = (),
    pip: tuple[str, ...] = (),
    data_resources: tuple[str, ...] = (),
    license_class: str = "open_source",
    install_notes: str = "",
    resource_constraints: dict[str, object] | None = None,
    method_schema: dict[str, str] | None = None,
    required_inputs: dict[str, tuple[str, ...]] | None = None,
    required_methods: dict[str, tuple[str, ...]] | None = None,
    required_settings: dict[str, tuple[str, ...]] | None = None,
    allowed_methods: dict[str, dict[str, tuple[str, ...]]] | None = None,
    allowed_settings: dict[str, dict[str, tuple[str, ...]]] | None = None,
    required_components: dict[str, tuple[str, ...]] | None = None,
    component_options: dict[str, dict[str, tuple[str, ...]]] | None = None,
    supported_system_types: dict[str, tuple[str, ...]] | None = None,
    validation_levels: dict[str, str] | None = None,
    electronic_state_model: str | None = None,
) -> BackendSpec:
    return BackendSpec(
        id=backend_id,
        display_name=display_name,
        runtime=runtime,
        capabilities=capabilities,
        description=description,
        python_modules=modules,
        executables=executables,
        environment_variables=environment,
        conda_packages=conda,
        pip_packages=pip,
        required_data_resources=data_resources,
        license_class=license_class,
        install_notes=install_notes,
        resource_constraints=resource_constraints or {},
        method_schema=method_schema or {},
        required_input_fields=required_inputs or {},
        required_method_fields=required_methods or {},
        required_setting_fields=required_settings or {},
        allowed_method_values=allowed_methods or {},
        allowed_setting_values=allowed_settings or {},
        required_component_roles=required_components or {},
        component_backend_options=component_options or {},
        supported_system_types=supported_system_types or {},
        validation_levels=validation_levels or {},
        electronic_state_model=electronic_state_model,
        parameter_specs=parameter_specs_for_backend(backend_id),
        fixed_parameter_specs=fixed_parameter_specs_for_backend(backend_id),
    )


_ASE_OPTIMIZER_CHOICES = ("bfgs", "lbfgs", "fire")


BACKEND_SPECS: tuple[BackendSpec, ...] = (
    _backend(
        "qcelemental", "QCElemental", "workflows",
        ("normalize_qcschema_molecule", "validate_qcschema_record"),
        "QCElemental 0.50.4 schema models and physical-data normalization without calculation execution.",
        modules=("qcelemental",), conda=("qcelemental=0.50.4",),
        required_settings={
            "normalize_qcschema_molecule": ("fix_center_of_mass", "fix_orientation"),
            "validate_qcschema_record": ("record_type",),
        },
    ),
    _backend(
        "cclib", "cclib", "workflows",
        ("parse_quantum_chemistry_output",),
        "cclib 1.8.1 parser for extracting selected properties from existing quantum-chemistry output files.",
        modules=("cclib",), conda=("cclib=1.8.1",),
        method_schema={
            "properties": (
                "action_settings.properties must be a non-empty list chosen from metadata, "
                "atom_coordinates, energies, gradients, hessian, vibrational_frequencies, "
                "vibrational_intensities, molecular_orbitals, charges, multipoles, and "
                "excited_states"
            ),
            "coordinate_frames": "action_settings.coordinate_frames is last or all",
            "include_orbital_coefficients": (
                "explicit action_settings boolean controlling large MO coefficient arrays"
            ),
            "include_excited_state_configurations": (
                "explicit action_settings boolean controlling excited-state configuration arrays"
            ),
            "max_array_elements": (
                "explicit action_settings integer limit between 1 and 100000000"
            ),
        },
        required_settings={
            "parse_quantum_chemistry_output": (
                "properties", "coordinate_frames", "include_orbital_coefficients",
                "include_excited_state_configurations", "max_array_elements",
            ),
        },
    ),
    _backend(
        "rdkit", "RDKit", "core",
        (
            "standardize_structure", "generate_3d_structure", "assign_protonation_states",
            "cluster_conformers", "align_molecular_structures",
            "calculate_molecular_descriptors", "calculate_molecular_fingerprint",
            "calculate_molecular_similarity", "search_local_substructures",
            "enumerate_tautomers", "enumerate_stereoisomers",
        ),
        "Cheminformatics structure standardization, hydrogen handling, and 3D embedding.",
        modules=("rdkit",), conda=("rdkit",),
        supported_system_types={"generate_3d_structure": ("single_connected_molecule",)},
        required_settings={
            "standardize_structure": ("largest_fragment", "neutralize", "canonical_tautomer"),
            "generate_3d_structure": ("random_seed",),
            "cluster_conformers": (
                "rmsd_cutoff_angstrom", "atom_selection", "prealign_conformers",
                "reorder_cluster_centers",
            ),
            "align_molecular_structures": ("reflect", "max_iterations"),
            "assign_protonation_states": ("ph", "rule"),
            "enumerate_tautomers": ("max_tautomers",),
            "enumerate_stereoisomers": ("max_isomers", "only_unassigned", "unique"),
        },
        required_methods={
            "calculate_molecular_fingerprint": ("fingerprint_type",),
            "calculate_molecular_similarity": ("fingerprint_type", "similarity_metric"),
            "search_local_substructures": ("query_format",),
        },
    ),
    _backend(
        "openbabel", "Open Babel", "quantum", ("generate_3d_structure",),
        "Open Babel 3D coordinate generation.", modules=("openbabel",), executables=("obabel",),
        conda=("openbabel",),
        required_methods={"generate_3d_structure": ("force_field",)},
    ),
    _backend(
        "acpype", "ACPYPE", "acpype",
        ("generate_small_molecule_topology", "convert_amber_topology_to_gromacs"),
        "ACPYPE 2023.10.27 GAFF-family small-molecule topology generation and explicit AMBER-to-GROMACS conversion.",
        modules=("acpype", "openbabel"), executables=("acpype",),
        environment=("CSB_ACPYPE_COMMAND",),
        conda=("acpype=2023.10.27", "openbabel=3.1.1", "ambertools=24.8"),
        required_methods={
            "generate_small_molecule_topology": (
                "atom_type", "charge_method", "net_charge", "multiplicity", "charge_program",
            ),
        },
        required_settings={
            "generate_small_molecule_topology": (
                "output_topologies", "maximum_charge_time_seconds",
                "merge_atom_types", "sort_atoms",
            ),
            "convert_amber_topology_to_gromacs": ("direct_conversion", "sort_atoms"),
        },
        allowed_methods={
            "generate_small_molecule_topology": {
                "atom_type": ("gaff", "gaff2", "amber", "amber2"),
                "charge_method": ("gas", "bcc", "user"),
                "charge_program": ("sqm", "mopac", "divcon"),
            },
        },
        allowed_settings={
            "generate_small_molecule_topology": {
                "output_topologies": ("all", "gmx", "cns", "charmm"),
            },
        },
        supported_system_types={
            "generate_small_molecule_topology": ("small_molecule",),
            "convert_amber_topology_to_gromacs": ("small_molecule", "biomolecule", "molecular_system"),
        },
        validation_levels={
            "generate_small_molecule_topology": "real_smoke",
            "convert_amber_topology_to_gromacs": "real_smoke",
        },
    ),

    _backend(
        "rdkit_etkdg", "RDKit ETKDG", "core", ("generate_conformer_ensemble",),
        "RDKit ETKDG conformer generation with agent-selected sampling settings.",
        modules=("rdkit",), conda=("rdkit",),
        supported_system_types={"generate_conformer_ensemble": ("single_connected_molecule",)},
        required_settings={"generate_conformer_ensemble": ("num_conformers", "random_seed")},
    ),
    _backend(
        "crest", "CREST", "reaction", ("generate_conformer_ensemble",),
        "CREST conformer search from an explicit starting geometry.", executables=("crest",),
        environment=("CSB_CREST_COMMAND",), conda=("crest", "xtb"),
        resource_constraints={
            "maximum_cpu_cores": 48,
            "reason": "CREST/xTB threads are set from the Agent-selected resource limits and capped on this server.",
        },
        method_schema={
            "method": "GFN1-xTB, GFN2-xTB, or GFN-FF; compact gfn1/gfn2/gfnff spellings are equivalent",
            "charge": "optional explicit integer molecular charge; otherwise taken from the starting structure",
            "multiplicity": "optional explicit positive spin multiplicity; otherwise taken from the starting structure",
            "solvation_model": "optional alpb or gbsa",
            "solvent": "required solvent name when solvation_model is supplied",
        },
        required_methods={"generate_conformer_ensemble": ("method",)},
        electronic_state_model="finite_molecular",
    ),
    _backend(
        "internal_statistics", "ChemScientistBench deterministic statistics", "core",
        ("rank_conformers_from_results",),
        "Deterministic sorting, degeneracy handling, and Boltzmann weighting of supplied scores.",
        required_settings={"rank_conformers_from_results": ("temperature_kelvin", "score_unit")},
    ),
    _backend(
        "internal_reaction_analysis", "ChemScientistBench reaction/coordination analysis", "core",
        ("enumerate_coordination_isomers", "validate_reaction_path", "analyze_reaction_coordinate"),
        (
            "Deterministic coordination-site enumeration and reaction-path analysis from "
            "explicitly supplied structures, paths, bond changes, and energies. It does not "
            "run electronic-structure calculations or infer a mechanism."
        ),
        required_settings={
            "enumerate_coordination_isomers": ("coordination_geometry", "max_isomers"),
            "validate_reaction_path": (
                "endpoint_rmsd_tolerance_angstrom",
                "maximum_image_step_rmsd_angstrom",
                "bond_distance_tolerance_angstrom",
            ),
            "analyze_reaction_coordinate": ("energy_unit",),
        },
        allowed_settings={
            "enumerate_coordination_isomers": {
                "coordination_geometry": (
                    "trigonal_bipyramidal", "square_pyramidal", "octahedral"
                ),
            },
            "analyze_reaction_coordinate": {
                "energy_unit": ("hartree", "kj/mol", "kcal/mol", "ev")
            },
        },
    ),
    _backend(
        "pdbfixer", "PDBFixer", "md",
        ("assign_protonation_states",),
        "Biomolecular structure repair and explicit pH-based hydrogen addition.",
        modules=("pdbfixer", "openmm"), conda=("pdbfixer", "openmm"),
        required_settings={
            "assign_protonation_states": ("ph",),
        },
    ),
    _backend(
        "pdb_tools", "pdb-tools", "core",
        (
            "select_structure_subset", "renumber_biomolecular_structure",
            "normalize_pdb_records",
        ),
        "Composable pdb-tools 2.7.0 record transformations exposed as bounded typed structure actions.",
        modules=("pdbtools",), executables=("pdb_selchain", "pdb_reres", "pdb_tidy"),
        pip=("pdb-tools==2.7.0",),
        required_settings={
            "select_structure_subset": ("chains", "models", "keep_heteroatoms"),
            "renumber_biomolecular_structure": (
                "starting_atom_serial", "starting_residue_number", "hybrid36",
            ),
            "normalize_pdb_records": ("sort_by", "strict_chain_breaks", "hybrid36"),
        },
    ),
    _backend(
        "rdkit_gasteiger", "RDKit Gasteiger charges", "core", ("assign_partial_charges",),
        "Gasteiger partial-charge assignment on a fixed molecular graph.", modules=("rdkit",),
        conda=("rdkit",), required_methods={"assign_partial_charges": ("charge_model",)},
    ),
    _backend(
        "openff_am1bcc", "OpenFF AM1-BCC", "openff", ("assign_partial_charges",),
        "OpenFF AM1-BCC partial-charge assignment through the AmberTools toolkit wrapper.",
        modules=("openff.toolkit",), executables=("antechamber", "sqm"),
        conda=("openff-toolkit", "ambertools"),
        required_methods={"assign_partial_charges": ("charge_model",)},
    ),
    _backend(
        "openff", "OpenFF Toolkit/Interchange", "openff", ("assign_force_field_parameters",),
        "OpenFF force-field parameter assignment and interchange serialization.",
        modules=("openff.toolkit", "openff.interchange"),
        conda=("openff-toolkit", "openff-interchange"),
        required_methods={"assign_force_field_parameters": ("force_field",)},
    ),
    _backend(
        "openmm_builder", "OpenMM system builder", "md",
        ("assign_force_field_parameters", "solvate_molecular_system"),
        "OpenMM force-field assignment and explicit solvent/ion construction.",
        modules=("openmm",), conda=("openmm",),
        required_methods={"assign_force_field_parameters": ("force_field",)},
        required_settings={
            "solvate_molecular_system": ("box_shape", "padding_angstrom", "solvent_model"),
        },
    ),
    _backend(
        "packmol", "Packmol", "md", ("solvate_molecular_system",),
        "Packmol construction of an explicitly specified molecular environment.",
        executables=("packmol",), conda=("packmol",),
        required_settings={
            "solvate_molecular_system": (
                "box_shape",
                "box_size_angstrom",
                "solvent_model",
                "solvent_path",
                "molecule_counts",
            ),
        },
    ),
    _backend(
        "pymatgen", "pymatgen", "workflows",
        (),
        "Materials structure, symmetry, supercell, and surface-slab operations with all structural choices supplied by the Agent.",
        modules=("pymatgen", "numpy"), conda=("pymatgen", "numpy"),
    ),
    _backend(
        "xtb", "xTB", "reaction",
        (
            "calculate_energy", "calculate_forces", "calculate_hessian",
            "optimize_geometry", "calculate_dipole_moment", "calculate_atomic_charges",
            "calculate_bond_orders",
        ),
        "Standalone xTB GFN energy, derivative, optimization, dipole, and population-analysis calculations.", executables=("xtb",),
        environment=("CSB_XTB_COMMAND",), conda=("xtb",),
        method_schema={
            "method": "gfn1, gfn1-xtb, gfn2, or gfn2-xtb",
            "charge": "optional explicit integer molecular charge",
            "unpaired_electrons": "optional explicit nonnegative integer number of unpaired electrons",
            "optimization_level": "crude, sloppy, loose, normal, tight, verytight, or extreme",
        },
        required_methods={
            action: ("method",) for action in (
                "calculate_energy", "calculate_forces", "calculate_hessian",
                "optimize_geometry", "calculate_dipole_moment", "calculate_atomic_charges",
                "calculate_bond_orders",
            )
        }, required_settings={
            "optimize_geometry": ("optimization_level",),
            "calculate_bond_orders": ("minimum_bond_order",),
        },
        allowed_methods={
            action: {"method": ("gfn1", "gfn1-xtb", "gfn2", "gfn2-xtb")}
            for action in (
                "calculate_energy", "calculate_forces", "calculate_hessian",
                "optimize_geometry", "calculate_dipole_moment", "calculate_atomic_charges",
                "calculate_bond_orders",
            )
        },
        allowed_settings={
            "optimize_geometry": {
                "optimization_level": (
                    "crude", "sloppy", "loose", "normal", "tight", "verytight", "extreme",
                )
            }
        },
        electronic_state_model="finite_molecular",
    ),
    _backend(
        "pyscf", "PySCF", "quantum",
        (
            "calculate_energy", "calculate_forces", "calculate_hessian",
            "calculate_dipole_moment", "calculate_atomic_charges", "calculate_orbitals",
            "calculate_excited_states",
        ),
        "PySCF molecular Hartree-Fock and density-functional energies, analytic derivatives, and electronic properties.", modules=("pyscf",),
        pip=("pyscf",), method_schema={"method": "rhf|uhf|rks|uks", "basis": "PySCF basis name"},
        required_methods={
            action: ("method", "basis") for action in
            (
                "calculate_energy", "calculate_forces", "calculate_hessian",
                "calculate_dipole_moment", "calculate_atomic_charges", "calculate_orbitals",
            )
        } | {"calculate_excited_states": ("method", "basis", "excited_state_method")},
        required_settings={
            "calculate_excited_states": ("number_of_states", "spin_symmetry"),
        },
        allowed_methods={
            "calculate_atomic_charges": {"population_analysis": ("mulliken",)},
            "calculate_excited_states": {"method": ("rhf", "rks"), "excited_state_method": ("tda", "tddft")},
        },
        allowed_settings={"calculate_excited_states": {"spin_symmetry": ("singlet", "triplet")}},
        electronic_state_model="finite_molecular",
    ),
    _backend(
        "gpaw", "GPAW", "gpaw",
        ("calculate_energy", "calculate_forces", "optimize_geometry"),
        "GPAW real-space or LCAO DFT for non-periodic structures with explicit PAW setup, spin, and convergence controls.",
        modules=("gpaw", "ase", "numpy"), executables=("gpaw",),
        conda=("gpaw=25.7.0", "ase", "numpy"),
        data_resources=("GPAW PAW setup datasets under .cache/software/shared/scientific-data/gpaw-setups",),
        method_schema={
            "mode": "fd or lcao for non-periodic structures",
            "xc": "explicit GPAW exchange-correlation functional",
            "grid_spacing_angstrom": "required for fd mode",
            "basis": "required for lcao mode",
            "spin_polarized": "explicit boolean; true requires initial_magnetic_moments",
        },
        required_methods={
            action: ("mode", "xc", "spin_polarized")
            for action in ("calculate_energy", "calculate_forces", "optimize_geometry")
        },
        allowed_methods={
            action: {"mode": ("fd", "lcao")}
            for action in ("calculate_energy", "calculate_forces", "optimize_geometry")
        },
        allowed_settings={"optimize_geometry": {"optimizer": _ASE_OPTIMIZER_CHOICES}},
        required_settings={
            "calculate_energy": ("vacuum_angstrom", "scf_energy_convergence_ev", "max_scf_cycles"),
            "calculate_forces": ("vacuum_angstrom", "scf_energy_convergence_ev", "max_scf_cycles"),
            "optimize_geometry": (
                "vacuum_angstrom", "scf_energy_convergence_ev", "max_scf_cycles",
                "force_threshold_ev_per_angstrom", "max_steps", "optimizer",
            ),
        },
    ),
    _backend(
        "nwchem", "NWChem", "nwchem",
        (
            "calculate_energy", "calculate_forces", "calculate_hessian",
            "calculate_dipole_moment", "calculate_atomic_charges",
        ),
        "NWChem single-geometry QCSchema calculations through QCEngine with explicit method, basis, convergence, and population/property requests.",
        modules=("qcengine", "qcelemental", "numpy"), executables=("nwchem",),
        environment=("NWCHEM_BASIS_LIBRARY",),
        conda=("nwchem=7.3.1", "qcengine=0.50.0", "qcelemental=0.50.4", "cclib"),
        data_resources=("NWChem basis libraries under .cache/envs/general-modern-openmpi5/share/nwchem/libraries",),
        method_schema={
            "method": "NWChem/QCEngine method such as hf, dft, mp2, or ccsd",
            "basis": "NWChem basis-library name",
            "functional": "required explicit XC functional when method=dft",
            "reference": "optional rhf, uhf, or rohf reference selection",
            "charge/multiplicity": "optional values overriding the supplied structure metadata",
        },
        required_methods={
            action: ("method", "basis")
            for action in (
                "calculate_energy", "calculate_forces", "calculate_hessian",
                "calculate_dipole_moment", "calculate_atomic_charges",
            )
        },
        required_settings={
            action: ("scf_convergence", "max_scf_cycles")
            for action in (
                "calculate_energy", "calculate_forces", "calculate_hessian",
                "calculate_dipole_moment", "calculate_atomic_charges",
            )
        },
        electronic_state_model="finite_molecular",
    ),
    _backend(
        "openmolcas", "OpenMolcas", "openmolcas",
        (
            "calculate_energy", "calculate_dipole_moment",
            "calculate_atomic_charges", "calculate_orbitals",
        ),
        "OpenMolcas v25.10 molecular HF/Kohn-Sham SCF energy, dipole, Mulliken-charge, and orbital-property calculations from typed structures and explicit SCF controls.",
        executables=("pymolcas",), environment=("CSB_OPENMOLCAS_COMMAND",),
        data_resources=("OpenMolcas v25.10 basis_library managed under .cache/software/installations/openmolcas/25.10",),
        install_notes="Locally compiled OpenMolcas v25.10 serial/OpenMP build with built-in Libxc.",
        method_schema={
            "method": "hf or dft",
            "basis": "explicit OpenMolcas basis-library label",
            "functional": "required explicit OpenMolcas/Libxc functional when method=dft",
            "charge/multiplicity": "optional explicit overrides of structure metadata",
        },
        required_methods={
            action: ("method", "basis")
            for action in (
                "calculate_energy", "calculate_dipole_moment",
                "calculate_atomic_charges", "calculate_orbitals",
            )
        },
        required_settings={
            action: (
                "use_symmetry", "use_uhf", "use_cholesky", "initial_guess",
                "max_scf_iterations", "scf_thresholds",
            )
            for action in (
                "calculate_energy", "calculate_dipole_moment",
                "calculate_atomic_charges", "calculate_orbitals",
            )
        },
        supported_system_types={
            action: ("molecule", "cluster")
            for action in (
                "calculate_energy", "calculate_dipole_moment",
                "calculate_atomic_charges", "calculate_orbitals",
            )
        },
        validation_levels={
            action: "real_smoke"
            for action in (
                "calculate_energy", "calculate_dipole_moment",
                "calculate_atomic_charges", "calculate_orbitals",
            )
        },
        electronic_state_model="finite_molecular",
    ),
    _backend(
        "multiwfn", "Multiwfn", "multiwfn",
        (
            "calculate_atomic_charges", "calculate_bond_orders",
            "calculate_electron_isodensity_surface",
        ),
        "Multiwfn 2026.7.15 noGUI wavefunction post-processing for explicit population analysis, bond orders, and batch molecular electron-isodensity surface areas/volumes.",
        executables=("Multiwfn_noGUI",), environment=("CSB_MULTIWFN_COMMAND",),
        license_class="custom_open_source_citation_required",
        data_resources=(
            "Agent-supplied fch/fchk/wfn/wfx/mwfn/Molden/47 wavefunction file; both required Multiwfn citations are returned in provenance",
        ),
        install_notes=(
            "Official 2026.7.15 Linux noGUI binary is managed under .cache/software/installations/multiwfn; "
            "the adapter uses fixed version-specific menu sequences and accepts no arbitrary menu script."
        ),
        method_schema={
            "population_analysis": "mulliken or lowdin",
            "bond_order_definition": "mayer, wiberg_lowdin, or mulliken",
            "surface_input": "wavefunction electron density or an external cube grid, inferred from the supplied file extension",
        },
        required_methods={
            "calculate_atomic_charges": ("population_analysis",),
            "calculate_bond_orders": ("bond_order_definition",),
        },
        required_settings={
            "calculate_bond_orders": ("minimum_bond_order",),
            "calculate_electron_isodensity_surface": (
                "cutoffs_au", "grid_spacing_bohr",
            ),
        },
        supported_system_types={
            "calculate_atomic_charges": ("molecular_wavefunction",),
            "calculate_bond_orders": ("molecular_wavefunction",),
            "calculate_electron_isodensity_surface": (
                "molecular_wavefunction", "molecular_density_grid",
            ),
        },
        validation_levels={
            "calculate_atomic_charges": "real_smoke",
            "calculate_bond_orders": "real_smoke",
            "calculate_electron_isodensity_surface": "real_smoke",
        },
    ),
    _backend(
        "critic2", "Critic2", "critic2",
        (
            "analyze_electron_density_topology", "calculate_atomic_basin_properties",
            "calculate_bader_charges",
        ),
        "Critic2 1.2.1081 QTAIM critical-point search and typed grid-basin integration over Agent-supplied fields.",
        executables=("critic2",), environment=("CSB_CRITIC2_COMMAND",),
        data_resources=(
            "Agent-supplied electron-density grid or compatible wavefunction file; an explicit separate structure file is required when the density file does not contain geometry",
        ),
        install_notes=(
            "The locally compiled GPL-3.0 development build is managed under "
            ".cache/software/installations/critic2/install-conda. The adapter exposes typed AUTO/CPREPORT "
            "controls and never accepts an arbitrary Critic2 command script."
        ),
        required_settings={
            "analyze_electron_density_topology": (
                "system_type", "density_format", "interpolation",
                "critical_point_types", "gradient_tolerance",
                "seed_strategy", "report_detail",
                "max_reported_critical_points",
            ),
            "calculate_atomic_basin_properties": (
                "system_type", "density_format", "interpolation",
                "partition_method", "non_nuclear_maxima",
                "all_maxima_non_atomic", "write_weight_cubes",
                "max_reported_basins", "laplacian_sum_tolerance",
            ),
            "calculate_bader_charges": (
                "system_type", "density_format", "interpolation",
                "partition_method", "non_nuclear_maxima",
                "all_maxima_non_atomic", "write_weight_cubes",
                "max_reported_basins", "laplacian_sum_tolerance",
            ),
        },
    ),
    _backend(
        "psi4", "Psi4", "psi4",
        ("calculate_energy", "calculate_hessian", "calculate_dipole_moment", "calculate_atomic_charges", "calculate_orbitals"),
        "Psi4 molecular electronic-structure calculations.", modules=("psi4",), executables=("psi4",),
        conda=("psi4",), required_methods={
            action: ("method", "basis") for action in
            ("calculate_energy", "calculate_hessian", "calculate_dipole_moment", "calculate_atomic_charges", "calculate_orbitals")
        },
        electronic_state_model="finite_molecular",
    ),
    _backend(
        "tblite", "TBLite", "quantum",
        ("calculate_energy", "calculate_forces", "calculate_hessian", "optimize_geometry", "calculate_dipole_moment"),
        "TBLite GFN calculator through its Python/ASE interface.", modules=("tblite", "ase"),
        pip=("tblite==0.4.0",), required_methods={
            action: ("method",) for action in
            ("calculate_energy", "calculate_forces", "calculate_hessian", "optimize_geometry", "calculate_dipole_moment")
        }, required_settings={
            "calculate_hessian": ("displacement_angstrom",),
            "optimize_geometry": ("fmax_ev_per_angstrom", "optimizer", "max_steps"),
        },
        method_schema={
            "method": "gfn1, gfn1-xtb, gfn2, or gfn2-xtb",
            "optimizer": "bfgs, lbfgs, or fire for optimize_geometry",
        },
        allowed_methods={
            action: {"method": ("gfn1", "gfn1-xtb", "gfn2", "gfn2-xtb")}
            for action in (
                "calculate_energy", "calculate_forces", "calculate_hessian",
                "optimize_geometry", "calculate_dipole_moment",
            )
        },
        allowed_settings={"optimize_geometry": {"optimizer": _ASE_OPTIMIZER_CHOICES}},
    ),
    _backend(
        "orca", "ORCA", "quantum",
        (
            "calculate_energy", "calculate_forces", "calculate_hessian", "optimize_geometry",
            "calculate_dipole_moment", "calculate_atomic_charges", "calculate_orbitals",
            "calculate_bond_orders", "calculate_excited_states",
            "calculate_correlated_electron_density", "export_electron_density_grid",
        ),
        (
            "Operator-provided ORCA 6.1.1 electronic-structure executable with an isolated "
            "OpenMPI 4.1.8 runtime. The Agent explicitly selects method, basis, solvation, "
            "and resources. This server's validated execution contract permits up to 48 "
            "CPU cores; the evaluator supplies the common compute timeout."
        ),
        executables=("orca", "orca_2json"), environment=("CSB_ORCA_COMMAND",),
        license_class="manual_license",
        install_notes=(
            "Configured from the operator-downloaded ORCA 6.1.1 installer under "
            ".cache/software/installations/orca/6.1.1 with the exact OpenMPI 4.1.8 runtime required by this "
            "ORCA build. Parallel Actions retain the Agent-selected PAL process count without "
            "automatic fallback or resource substitution."
        ),
        resource_constraints={
            "maximum_cpu_cores": 48,
            "reason": (
                "The current 64-online-CPU server reserves capacity for the service and exposes "
                "at most 48 ORCA MPI processes per synchronous Action."
            ),
        },
        method_schema={
            "method": "ORCA method/functional keyword",
            "basis": "ORCA orbital basis keyword or method_default/auto for a built-in 3c composite method",
            "basis_conditional": (
                "Non-composite ORCA methods require a concrete method_spec.basis. "
                "HF-3c, B97-3c, r2SCAN-3c, PBEh-3c, B3LYP-3c, and wB97X-3c "
                "include their orbital basis and require basis to be omitted or set to "
                "method_default/auto; the sentinel is never emitted as an ORCA keyword."
            ),
            "dispersion": "optional ORCA dispersion keyword",
            "solvation_model": "optional cpcm or smd implicit-solvation model",
            "solvent": "required solvent name when solvation_model is supplied",
            "charge": "optional explicit molecular charge",
            "multiplicity": "optional explicit spin multiplicity",
            "density_type": "scf, relaxed_mp2, or unrelaxed_ccsd; unavailable combinations are rejected rather than silently substituted",
            "auxiliary_basis": "optional ORCA auxiliary/C basis keyword for MP2 and double-hybrid methods",
            "frozen_core": "optional explicit boolean; false emits NoFrozenCore",
            "pmodel": "optional explicit boolean enabling ORCA PModel for the density calculation",
        },
        required_methods={
            action: ("method",) for action in (
                "calculate_energy", "calculate_forces", "calculate_hessian", "optimize_geometry",
                "calculate_dipole_moment", "calculate_orbitals", "calculate_bond_orders",
            )
        } | {
            "calculate_atomic_charges": ("method", "population_analysis"),
            "calculate_excited_states": ("method", "excited_state_method"),
            "calculate_correlated_electron_density": (
                "method", "density_type",
            ),
        },
        required_settings={
            "optimize_geometry": ("optimization_convergence", "max_steps"),
            "calculate_bond_orders": ("minimum_bond_order",),
            "calculate_excited_states": (
                "number_of_states", "spin_symmetry",
                "excited_energy_tolerance_hartree", "residual_tolerance",
            ),
            "calculate_correlated_electron_density": (
                "scf_convergence", "max_scf_cycles", "stability_analysis",
            ),
            "export_electron_density_grid": ("density_source", "output_format"),
        },
        allowed_methods={
            action: {"solvation_model": ("cpcm", "smd")}
            for action in (
                "calculate_energy", "calculate_forces", "calculate_hessian",
                "optimize_geometry", "calculate_dipole_moment",
                "calculate_atomic_charges", "calculate_orbitals",
                "calculate_bond_orders",
            )
        } | {
            "calculate_atomic_charges": {"solvation_model": ("cpcm", "smd"), "population_analysis": ("mulliken", "loewdin")},
            "calculate_excited_states": {
                "solvation_model": ("cpcm", "smd"),
                "excited_state_method": ("tda", "tddft"),
            },
            "calculate_correlated_electron_density": {
                "density_type": ("scf", "relaxed_mp2", "unrelaxed_ccsd"),
            }
        },
        allowed_settings={
            "optimize_geometry": {
                "optimization_convergence": ("Loose", "Normal", "Tight", "VeryTight")
            },
            "calculate_excited_states": {"spin_symmetry": ("singlet",)},
            "calculate_correlated_electron_density": {
                "scf_convergence": ("LooseSCF", "TightSCF", "VeryTightSCF"),
            },
            "export_electron_density_grid": {
                "density_source": ("scf", "relaxed_mp2", "mdci"),
                "output_format": ("wfn", "wfx", "cube"),
            },
        },
        electronic_state_model="finite_molecular",
    ),
    _backend(
        "gaussian", "Gaussian 16", "gaussian",
        ("calculate_energy", "calculate_hessian", "optimize_geometry", "calculate_dipole_moment", "calculate_excited_states"),
        "Operator-provided Gaussian 16 C.01 SCF/DFT jobs, including vertical TD-DFT/TDA singlet or triplet excitations from a restricted closed-shell DFT reference.",
        executables=("g16", "formchk"),
        environment=("CSB_GAUSSIAN_COMMAND", "CSB_GAUSSIAN_FORMCHK_COMMAND"),
        license_class="commercial_license",
        install_notes=(
            "Configured from the operator-provided Gaussian 16 C.01 distribution under "
            ".cache/software/installations/gaussian/g16; the adapter accepts no arbitrary route deck."
        ),
        resource_constraints={
            "maximum_cpu_cores": 48,
            "reason": (
                "The current 64-online-CPU server reserves capacity for the service and "
                "exposes at most 48 Gaussian shared-memory cores per synchronous Action."
            ),
        },
        method_schema={
            "method": "Gaussian SCF or DFT method keyword",
            "basis": "Gaussian built-in basis-set keyword",
            "dispersion": "optional single Gaussian dispersion route keyword",
            "solvation_model": "optional pcm, cpcm, or smd implicit-solvation model",
            "solvent": "required Gaussian solvent name when solvation_model is supplied",
            "charge": "optional explicit molecular charge",
            "multiplicity": "optional explicit spin multiplicity",
        },
        required_methods={
            action: ("method", "basis")
            for action in ("calculate_energy", "calculate_hessian", "optimize_geometry", "calculate_dipole_moment")
        } | {"calculate_excited_states": ("method", "basis", "excited_state_method")},
        required_settings={
            "calculate_energy": ("scf_convergence",),
            "calculate_hessian": ("scf_convergence",),
            "calculate_dipole_moment": ("scf_convergence",),
            "optimize_geometry": ("scf_convergence", "optimization_convergence", "max_steps"),
            "calculate_excited_states": ("scf_convergence", "number_of_states", "spin_symmetry"),
        },
        allowed_methods={
            action: {"solvation_model": ("pcm", "cpcm", "smd")}
            for action in (
                "calculate_energy", "calculate_hessian", "optimize_geometry",
                "calculate_dipole_moment",
            )
        } | {
            "calculate_excited_states": {
                "method": GAUSSIAN_EXCITED_FUNCTIONALS,
                "excited_state_method": ("tddft", "tda"),
                "solvation_model": ("pcm", "cpcm", "smd"),
            }
        },
        allowed_settings={
            "optimize_geometry": {
                "scf_convergence": ("Loose", "Tight", "VeryTight"),
                "optimization_convergence": ("Loose", "Tight", "VeryTight"),
            },
            "calculate_excited_states": {
                "scf_convergence": ("Loose", "Tight", "VeryTight"),
                "spin_symmetry": ("singlet", "triplet"),
            },
        },
        electronic_state_model="finite_molecular",
    ),
    _backend(
        "ase_emt", "ASE EMT", "core", ("calculate_energy", "calculate_forces", "calculate_hessian", "optimize_geometry"),
        "ASE bundled EMT reference calculator, mainly for validation and small supported element sets.",
        modules=("ase.calculators.emt",), pip=("ase",), required_settings={
            "calculate_hessian": ("displacement_angstrom",),
            "optimize_geometry": ("fmax_ev_per_angstrom", "optimizer", "max_steps"),
        },
        allowed_settings={"optimize_geometry": {"optimizer": _ASE_OPTIMIZER_CHOICES}},
    ),
    _backend(
        "internal_vibrations", "ChemScientistBench vibrational analysis", "core", ("derive_vibrational_modes",),
        "Mass-weighted Hessian diagonalization with explicit units and linearity handling.", modules=("ase", "numpy"), pip=("ase", "numpy"),
        method_schema={
            "hessian": "full Hessian object, full ArtifactRef, compact {artifact_id}, or artifact-id string",
            "structure": "matching AtomicStructure or its ArtifactRef",
            "linearity": "linear, nonlinear, or explicitly selected auto metadata",
        },
        required_settings={"derive_vibrational_modes": ("linearity",)},
        allowed_settings={
            "derive_vibrational_modes": {"linearity": ("linear", "nonlinear", "auto")}
        },
    ),
    _backend(
        "internal_spectroscopy", "ChemScientistBench spectrum builder", "core",
        ("derive_ir_spectrum", "derive_uv_vis_spectrum"),
        "Deterministic line/broadened spectrum construction from supplied frequencies and intensities.", modules=("numpy",), pip=("numpy",),
        required_settings={
            "derive_ir_spectrum": ("broadening", "fwhm_cm1"),
            "derive_uv_vis_spectrum": (
                "broadening", "fwhm_ev", "minimum_energy_ev",
                "maximum_energy_ev", "grid_points",
            ),
        },
    ),
    _backend(
        "goodvibes",
        "GoodVibes",
        "goodvibes",
        (
            "derive_thermochemistry",
            "scan_thermochemistry_temperature",
            "analyze_thermochemical_ensemble",
            "validate_thermochemistry_inputs",
            "analyze_thermochemical_selectivity",
            "analyze_reaction_free_energy_profile",
        ),
        (
            "GoodVibes 4.3.0 post-processing for explicit Gaussian, ORCA, NWChem, Q-Chem, "
            "xTB, or ASE-extxyz outputs: RRHO/quasi-harmonic thermochemistry, temperature "
            "analysis, conformer populations, selectivity, consistency checks, and reaction "
            "free-energy profiles. It never runs or chooses the upstream quantum calculation. "
            "xTB logs missing geometry needed for mass/rotation require their matching inputs.structure "
            "in derive_thermochemistry; complete logs retain their native metadata. Missing required geometry is an input error."
        ),
        modules=("goodvibes",),
        executables=("goodvibes",),
        pip=("goodvibes[full]==4.3.0",),
        install_notes=(
            "Pinned GoodVibes 4.3.0 with full JSON/CSV/Parquet/plot dependencies; official "
            "examples ship with the installed package under goodvibes/examples. "
            "The supported Python surface includes goodvibes.api.compute_thermo/compute_batch; "
            "goodvibes.gaussian and goodvibes.orca are not public modules. Prefer the preset "
            "Action or CLI unless a documented public API is explicitly required."
        ),
        method_schema={
            "single_point_correction_suffix": (
                "optional explicit GoodVibes --spc suffix; derive_thermochemistry accepts the "
                "matching high-level calculation as inputs.single_point_output_file and stages "
                "a safe frequency/SPC filename pair. A legacy matching file beside the frequency "
                "output remains accepted when the explicit input is omitted. The pair must have "
                "matching ordered atoms, geometry, charge and multiplicity; method/basis may differ. "
                "Supply separate completed logs so energy and geometry provenance can be checked"
            ),
            "custom_file_extensions": (
                "optional list of additional accepted extensions such as .qfi or .gaussian"
            ),
            "exclude_pattern": "optional explicit filename glob excluded by GoodVibes",
            "free_space_solvent": (
                "optional GoodVibes free-space solvent correction name; supported names are "
                "version-specific and must be selected by the Agent"
            ),
            "media_solvent": (
                "optional GoodVibes --media solution solvent; supported names are "
                "version-specific and must be selected by the Agent"
            ),
            "frequency_scale_factor": (
                "action_settings positive number or explicit 'auto'; mapped to --vscal, "
                "never to --fs"
            ),
            "zpe_scale_factor": (
                "action_settings positive number, 'auto', or 'same_as_frequency'; combinations "
                "that the GoodVibes CLI cannot represent faithfully are rejected"
            ),
            "quasi_harmonic_conditionals": (
                "grimme/truhlar entropy requires entropy_frequency_cutoff_cm1; grimme also "
                "requires free_rotor_inertia_model; Head-Gordon enthalpy requires "
                "enthalpy_frequency_cutoff_cm1"
            ),
            "population_basis_conditionals": (
                "population_basis=quasi_harmonic_gibbs requires entropy_model=grimme or "
                "truhlar; provide entropy_frequency_cutoff_cm1, and for grimme also provide "
                "free_rotor_inertia_model"
            ),
            "standard_state_conditionals": (
                "custom_concentration requires action_settings.concentration_mol_l"
            ),
            "imaginary_frequency_conditionals": (
                "invert_below_threshold requires action_settings.imaginary_frequency_threshold_cm1"
            ),
            "duplicate_conditionals": (
                "deduplicate_structures=true requires explicit energy, rotational, and nullable "
                "RMSD duplicate cutoffs"
            ),
        },
        required_inputs={
            "derive_thermochemistry": ("output_file",),
            "scan_thermochemistry_temperature": ("output_files", "temperatures_kelvin"),
            "analyze_thermochemical_ensemble": ("output_files",),
            "validate_thermochemistry_inputs": ("output_files",),
            "analyze_thermochemical_selectivity": ("output_files", "label_groups"),
            "analyze_reaction_free_energy_profile": (
                "output_files", "profile_definition_file",
            ),
        },
        required_settings={
            "derive_thermochemistry": (
                "temperature_kelvin", "standard_state", "entropy_model",
                "enthalpy_model", "frequency_scale_factor", "zpe_scale_factor",
                "symmetry_correction", "imaginary_frequency_policy",
            ),
            "scan_thermochemistry_temperature": (
                "standard_state", "entropy_model", "enthalpy_model",
                "frequency_scale_factor", "zpe_scale_factor", "symmetry_correction",
                "imaginary_frequency_policy",
            ),
            "analyze_thermochemical_ensemble": (
                "temperature_kelvin", "standard_state", "entropy_model",
                "enthalpy_model", "frequency_scale_factor", "zpe_scale_factor",
                "symmetry_correction", "imaginary_frequency_policy", "population_basis",
                "deduplicate_structures",
            ),
            "validate_thermochemistry_inputs": (
                "temperature_kelvin", "standard_state", "entropy_model",
                "enthalpy_model", "frequency_scale_factor", "zpe_scale_factor",
                "symmetry_correction", "imaginary_frequency_policy",
                "duplicate_energy_cutoff_kcal_mol",
                "duplicate_rotational_cutoff_fraction", "duplicate_rmsd_cutoff_angstrom",
            ),
            "analyze_thermochemical_selectivity": (
                "temperature_kelvin", "standard_state", "entropy_model",
                "enthalpy_model", "frequency_scale_factor", "zpe_scale_factor",
                "symmetry_correction", "imaginary_frequency_policy", "population_basis",
                "deduplicate_structures",
            ),
            "analyze_reaction_free_energy_profile": (
                "temperature_kelvin", "standard_state", "entropy_model",
                "enthalpy_model", "frequency_scale_factor", "zpe_scale_factor",
                "symmetry_correction", "imaginary_frequency_policy",
                "profile_ensemble_mode",
            ),
        },
        allowed_settings={
            action_id: {
                "standard_state": ("gas_1atm", "solution_1mol_l", "custom_concentration"),
                "entropy_model": ("rrho", "grimme", "truhlar"),
                "enthalpy_model": ("rrho", "head_gordon"),
                "imaginary_frequency_policy": ("retain", "invert_below_threshold"),
                "free_rotor_inertia_model": ("global", "per_conformer"),
                **(
                    {"population_basis": ("electronic_energy", "quasi_harmonic_gibbs")}
                    if action_id in {
                        "analyze_thermochemical_ensemble",
                        "analyze_thermochemical_selectivity",
                    }
                    else {}
                ),
                **(
                    {
                        "profile_ensemble_mode": (
                            "gconf", "lowest_conformer", "boltzmann_without_gconf",
                        )
                    }
                    if action_id == "analyze_reaction_free_energy_profile"
                    else {}
                ),
            }
            for action_id in (
                "derive_thermochemistry",
                "scan_thermochemistry_temperature",
                "analyze_thermochemical_ensemble",
                "validate_thermochemistry_inputs",
                "analyze_thermochemical_selectivity",
                "analyze_reaction_free_energy_profile",
            )
        },
        validation_levels={
            "derive_thermochemistry": "validated",
            "scan_thermochemistry_temperature": "validated",
            "analyze_thermochemical_ensemble": "validated",
            "validate_thermochemistry_inputs": "validated",
            "analyze_thermochemical_selectivity": "validated",
            "analyze_reaction_free_energy_profile": "validated",
        },
    ),
    _backend(
        "geometric", "geomeTRIC", "nwchem", ("optimize_geometry",),
        "geomeTRIC 1.1.1 molecular geometry optimization driven by the exact energy/force backend and settings selected in component_backends.calculator.",
        modules=("geometric", "numpy"), pip=("geometric==1.1.1",),
        method_schema={
            "calculator_method": "complete method_spec mapping passed unchanged to the Agent-selected calculator backend",
            "calculator_action_settings": (
                "action-keyed mapping with both calculate_energy and calculate_forces objects; "
                "each object must contain the settings required by the exact Agent-selected "
                "component_backends.calculator"
            ),
        },
        required_methods={"optimize_geometry": ("calculator_method",)},
        required_settings={
            "optimize_geometry": (
                "calculator_action_settings", "coordinate_system", "max_iterations",
                "trust_radius_angstrom", "minimum_trust_radius_angstrom",
                "maximum_trust_radius_angstrom", "hessian_strategy",
                "project_rigid_force_torque", "convergence_energy_hartree",
                "convergence_grms_hartree_per_bohr",
                "convergence_gmax_hartree_per_bohr", "convergence_drms_angstrom",
                "convergence_dmax_angstrom", "rigid_fragments",
                "constraint_algorithm", "constraint_enforcement_tolerance",
            ),
        },
        required_components={"optimize_geometry": ("calculator",)},
        component_options={
            "optimize_geometry": {
                "calculator": (
                    "xtb", "pyscf", "tblite", "gpaw", "nwchem", "orca",
                    "ase_emt",
                ),
            },
        },
        supported_system_types={"optimize_geometry": ("molecule", "cluster")},
        validation_levels={"optimize_geometry": "validated"},
        electronic_state_model="finite_molecular",
    ),
    _backend(
        "sella", "Sella", "sella", ("optimize_geometry", "locate_transition_state"),
        "Sella 2.5.0 order-0 minimum optimization and order-1 transition-state search driven by the exact energy/force backend and settings selected in component_backends.calculator.",
        modules=("sella", "ase", "numpy"), pip=("sella==2.5.0",),
        method_schema={
            "calculator_method": "complete method_spec mapping passed unchanged to the Agent-selected calculator backend",
            "calculator_action_settings": (
                "action-keyed mapping with both calculate_energy and calculate_forces objects, "
                "for example {'calculate_energy': {}, 'calculate_forces': {}} when the selected "
                "calculator declares no nested settings"
            ),
        },
        required_methods={
            action: ("calculator_method",)
            for action in ("optimize_geometry", "locate_transition_state")
        },
        required_settings={
            action: (
                "calculator_action_settings", "force_threshold_ev_per_angstrom",
                "max_steps", "internal_coordinates", "initial_trust_radius",
                "minimum_model_quality", "finite_difference_step",
                "three_point_differences", "steps_per_diagonalization",
                "diagonalization_interval", "allow_fragments",
                "refine_initial_hessian_iterations",
            )
            for action in ("optimize_geometry", "locate_transition_state")
        },
        required_components={
            action: ("calculator",)
            for action in ("optimize_geometry", "locate_transition_state")
        },
        component_options={
            action: {
                "calculator": (
                    "xtb", "pyscf", "tblite", "gpaw", "nwchem", "orca",
                    "ase_emt",
                ),
            }
            for action in ("optimize_geometry", "locate_transition_state")
        },
        supported_system_types={
            action: ("molecule", "cluster")
            for action in ("optimize_geometry", "locate_transition_state")
        },
        validation_levels={
            action: "validated"
            for action in ("optimize_geometry", "locate_transition_state")
        },
        electronic_state_model="finite_molecular",
    ),
    _backend(
        "pysisyphus", "pysisyphus", "reaction",
        (
            "locate_transition_state", "search_reaction_path",
            "scan_reaction_coordinates", "trace_intrinsic_reaction_coordinate",
        ),
        (
            "pysisyphus transition-state, double-ended chain-of-states, relaxed coordinate "
            "scan, and IRC algorithms using explicit structures and calculator settings. "
            "Path optimizer compatibility: neb accepts qm/fire/lbfgs/sd; growing_string "
            "requires string; freezing_string requires sd and an even number of internal images. "
            "At least four total images are required by the installed path driver."
        ),
        modules=("pysisyphus",), executables=("pysis",), pip=("pysisyphus==1.0.0",),
        resource_constraints={
            "maximum_cpu_cores": 48,
            "reason": "Calculator processes/threads remain exactly Agent-selected, capped at 48 on this server.",
        },
        method_schema={
            "calculator_backend": "exact native pysisyphus calculator type: xtb, pyscf, or orca",
            "method": (
                "method interpreted by the explicitly selected calculator_backend; for xtb use "
                "GFN0-xTB, GFN1-xTB, GFN2-xTB, or GFN-FF (compact gfn0/gfn1/gfn2/gfnff "
                "spellings are equivalent)"
            ),
            "basis": "basis-set label used by calculator_backend=pyscf and optionally by orca",
            "functional": "DFT functional used when calculator_backend=pyscf and method denotes DFT",
            "charge": "explicit integer molecular charge; otherwise taken from the supplied structure",
            "multiplicity": "explicit positive spin multiplicity; otherwise taken from the supplied structure",
            "solvation_model": "optional alpb/gbsa for xTB or cpcm/smd for ORCA",
            "solvent": (
                "required solvent name when solvation_model is supplied; xTB 6.7 validates "
                "its exact built-in ALPB/GBSA parameter set and does not provide ethanol"
            ),
            "pyscf_basis_conditional": "calculator_backend=pyscf requires method_spec.basis",
            "hessian_init": (
                "explicit pysisyphus initial-Hessian strategy; calc requests an exact Hessian, "
                "whereas unit/fischer/lindh/simple/swart/xtb/xtb1/xtbff select the named model"
            ),
        },
        required_methods={
            action: ("calculator_backend", "method")
            for action in (
                "locate_transition_state", "search_reaction_path",
                "scan_reaction_coordinates", "trace_intrinsic_reaction_coordinate",
            )
        },
        required_settings={
            "locate_transition_state": ("optimizer", "convergence", "max_cycles", "hessian_init"),
            "search_reaction_path": (
                "path_method", "interpolation", "images", "optimizer",
                "convergence", "max_cycles", "climb",
            ),
            "scan_reaction_coordinates": (
                "coordinate_type", "atom_indices", "start_value", "end_value",
                "value_unit", "steps", "optimizer", "convergence", "max_cycles",
                "hessian_init",
            ),
            "trace_intrinsic_reaction_coordinate": ("integrator", "step_length", "max_cycles", "forward", "backward", "hessian_init"),
        },
        allowed_methods={
            action: {
                "calculator_backend": ("xtb", "pyscf", "orca"),
                "solvation_model": ("alpb", "gbsa", "cpcm", "smd"),
            }
            for action in (
                "locate_transition_state", "search_reaction_path",
                "scan_reaction_coordinates", "trace_intrinsic_reaction_coordinate",
            )
        },
        allowed_settings={
            "locate_transition_state": {
                "optimizer": ("rsprfo", "prfo", "trim", "rsirfo", "irfo"),
                "convergence": ("nwchem_loose", "gau_loose", "gau", "gau_tight", "gau_vtight", "baker", "never"),
                "hessian_init": ("calc", "unit", "fischer", "lindh", "simple", "swart", "xtb", "xtb1", "xtbff"),
            },
            "search_reaction_path": {
                "path_method": ("neb", "growing_string", "freezing_string"),
                "interpolation": ("linear", "idpp", "redund"),
                "optimizer": ("qm", "fire", "lbfgs", "string", "sd"),
                "convergence": ("nwchem_loose", "gau_loose", "gau", "gau_tight", "gau_vtight", "baker", "never"),
            },
            "scan_reaction_coordinates": {
                "coordinate_type": ("bond", "angle", "dihedral"),
                "value_unit": ("angstrom", "degree", "radian"),
                "optimizer": ("rfo", "lbfgs", "fire"),
                "convergence": ("nwchem_loose", "gau_loose", "gau", "gau_tight", "gau_vtight", "baker", "never"),
                "hessian_init": ("calc", "unit", "fischer", "lindh", "simple", "swart", "xtb", "xtb1", "xtbff"),
            },
            "trace_intrinsic_reaction_coordinate": {
                "integrator": ("dvv", "euler", "eulerpc", "gs", "imk", "lqa", "modekill", "rk4"),
                "hessian_init": ("calc", "unit", "fischer", "lindh", "simple", "swart", "xtb", "xtb1", "xtbff"),
            },
        },
        electronic_state_model="finite_molecular",
    ),
    _backend(
        "cantera", "Cantera", "reaction", ("calculate_chemical_equilibrium", "integrate_reaction_network"),
        "Cantera equilibrium and mechanism-based kinetic integration.", modules=("cantera",), conda=("cantera",),
        required_settings={
            "calculate_chemical_equilibrium": ("temperature_kelvin", "pressure_pa", "equilibrium_mode"),
            "integrate_reaction_network": ("time_end_seconds", "num_points"),
        },
    ),
    _backend(
        "scipy", "SciPy", "reaction", ("integrate_reaction_network",),
        "SciPy integration of an explicitly supplied mass-action network.", modules=("scipy",), pip=("scipy",),
        required_settings={"integrate_reaction_network": ("time_end_seconds", "num_points")},
    ),
    _backend(
        "pyfrag", "PyFrag", "reaction",
        (
            "analyze_activation_strain_profile",
            "summarize_activation_strain_profile",
            "validate_activation_strain_profile",
        ),
        "PyFrag 2019.02 activation-strain analysis with one ORCA template for a neutral complex and two neutral fragments.",
        executables=("pyfrag-orca",),
        environment=("CSB_PYFRAG_COMMAND",),
        install_notes=(
            "Pinned LGPL-3.0 v1.0.0 source with the tracked Python 3 tokenization and ORCA 6 "
            "final-energy compatibility patch. ORCA itself requires separate registration/download."
        ),
        required_methods={
            "analyze_activation_strain_profile": ("orca_keywords", "charge", "multiplicity"),
        },
        allowed_methods={"analyze_activation_strain_profile": {"charge": ("0",)}},
        required_settings={
            "analyze_activation_strain_profile": (
                "path_format", "path_type", "fragment_1_name", "fragment_2_name",
                "fragment_1_atom_indices", "fragment_2_atom_indices",
                "fragment_1_reference_energy_kcal_mol",
                "fragment_2_reference_energy_kcal_mol",
                "reaction_coordinate_atom_indices", "maximum_path_points",
            ),
            "summarize_activation_strain_profile": ("maximum_records",),
            "validate_activation_strain_profile": (
                "energy_closure_tolerance_kcal_mol", "expected_path_point_count",
            ),
        },
        allowed_settings={
            "analyze_activation_strain_profile": {
                "path_format": ("amv", "xyz"),
                "path_type": ("irc", "lt"),
            },
        },
        supported_system_types={
            "analyze_activation_strain_profile": ("molecular_reaction_path",),
            "summarize_activation_strain_profile": ("pyfrag_activation_strain_table",),
            "validate_activation_strain_profile": ("pyfrag_activation_strain_table",),
        },
        validation_levels={
            "analyze_activation_strain_profile": "real_smoke",
            "summarize_activation_strain_profile": "real_smoke",
            "validate_activation_strain_profile": "real_smoke",
        },
    ),
    _backend(
        "bagel", "BAGEL", "bagel",
        (
            "calculate_multireference_state_energies",
            "calculate_multireference_nuclear_gradient",
            "calculate_nonadiabatic_coupling_vector",
        ),
        "BAGEL 1.2.2 state-averaged CASSCF and XMS-CASPT2 energies, analytical gradients, and nonadiabatic couplings with explicit active spaces.",
        executables=("BAGEL",),
        environment=(
            "CSB_BAGEL_COMMAND", "CSB_BAGEL_MPIRUN_COMMAND",
            "CSB_BAGEL_RAW_COMMAND", "CSB_BAGEL_BASIS_DIRECTORY",
        ),
        install_notes=(
            "GPL-3.0+ v1.2.2 source and Ubuntu 22.04 1.2.2-3ubuntu1 MPICH binary plus "
            "its redistribution-compatible runtime libraries are cached locally."
        ),
        method_schema={
            "multireference_method": "casscf or xms-caspt2; state-energy Action accepts casscf only",
            "basis": "exact bundled BAGEL orbital-basis name",
            "density_fitting_basis": "exact bundled BAGEL JK-fitting basis name",
            "active_orbitals": "positive CASSCF active-orbital count",
            "closed_orbitals": "nonnegative doubly occupied closed-orbital count",
            "active_orbital_indices": "optional explicit one-based orbital list whose length equals active_orbitals",
            "caspt2_options": "required mapping for xms-caspt2: imaginary_shift_hartree, freeze_core, and sssr",
        },
        required_methods={
            action: (
                "multireference_method", "basis", "density_fitting_basis", "charge",
                "multiplicity", "active_orbitals", "closed_orbitals", "state_count",
                "casscf_convergence", "fci_convergence", "casscf_max_iterations",
            )
            for action in (
                "calculate_multireference_state_energies",
                "calculate_multireference_nuclear_gradient",
                "calculate_nonadiabatic_coupling_vector",
            )
        },
        required_settings={
            "calculate_multireference_state_energies": (
                "maximum_returned_states", "mpi_ranks", "threads_per_rank",
            ),
            "calculate_multireference_nuclear_gradient": (
                "state_index", "max_zvector_iterations", "mpi_ranks", "threads_per_rank",
            ),
            "calculate_nonadiabatic_coupling_vector": (
                "state_index_1", "state_index_2", "coupling_type",
                "max_zvector_iterations", "mpi_ranks", "threads_per_rank",
            ),
        },
        allowed_methods={
            "calculate_multireference_state_energies": {
                "multireference_method": ("casscf",),
            },
            "calculate_multireference_nuclear_gradient": {
                "multireference_method": ("casscf", "xms-caspt2"),
            },
            "calculate_nonadiabatic_coupling_vector": {
                "multireference_method": ("casscf", "xms-caspt2"),
            },
        },
        allowed_settings={
            "calculate_nonadiabatic_coupling_vector": {
                "coupling_type": ("full", "interstate", "etf", "noweight"),
            },
        },
        supported_system_types={
            action: ("molecular_atomic_structure",)
            for action in (
                "calculate_multireference_state_energies",
                "calculate_multireference_nuclear_gradient",
                "calculate_nonadiabatic_coupling_vector",
            )
        },
        validation_levels={
            action: "real_smoke"
            for action in (
                "calculate_multireference_state_energies",
                "calculate_multireference_nuclear_gradient",
                "calculate_nonadiabatic_coupling_vector",
            )
        },
        electronic_state_model="finite_molecular",
    ),
    _backend(
        "openmm", "OpenMM", "md",
        (
            "minimize_system_energy", "propagate_dynamics",
            "calculate_force_field_energy", "calculate_force_field_forces",
        ),
        "OpenMM force/energy evaluation, minimization, and one-segment dynamics propagation.", modules=("openmm",), conda=("openmm",),
        required_settings={
            "minimize_system_energy": ("force_tolerance_kj_mol_nm", "max_iterations"),
            "propagate_dynamics": ("ensemble", "temperature_kelvin", "timestep_fs", "steps", "report_interval"),
            "calculate_force_field_energy": ("use_saved_state", "enforce_periodic_box"),
            "calculate_force_field_forces": ("use_saved_state", "enforce_periodic_box"),
        },
    ),
    _backend(
        "gromacs", "GROMACS", "md", ("minimize_system_energy", "propagate_dynamics"),
        "GROMACS execution from typed ParameterizedSystem artifacts and explicit segment settings.",
        executables=("gmx",), environment=("CSB_GROMACS_COMMAND",), conda=("gromacs",),
        required_settings={
            "minimize_system_energy": ("force_tolerance_kj_mol_nm", "max_iterations"),
            "propagate_dynamics": (
                "ensemble", "temperature_kelvin", "timestep_fs", "steps", "report_interval",
                "generate_velocities",
            ),
        },
        install_notes=(
            "For propagate_dynamics, generate_velocities=true also requires an explicit random_seed. "
            "NVT/NPT additionally require explicit temperature_coupling_groups; no coupling group is chosen implicitly."
        ),
    ),
    _backend(
        "mdanalysis", "MDAnalysis", "md",
        (
            "calculate_trajectory_rmsd",
            "calculate_dihedral_distribution", "calculate_hydrogen_bonds",
        ),
        "Trajectory analysis with explicit atom selections and analysis parameters.", modules=("MDAnalysis",), pip=("MDAnalysis",),
        required_settings={
            "calculate_trajectory_rmsd": ("selection",),
            "calculate_dihedral_distribution": ("periodic",),
            "calculate_hydrogen_bonds": (
                "donor_selection", "hydrogen_selection", "acceptor_selection",
                "donor_hydrogen_cutoff_angstrom", "donor_acceptor_cutoff_angstrom",
                "angle_cutoff_degrees", "update_selections", "start_frame",
                "stop_frame", "frame_stride", "max_events",
            ),
        },
    ),
    _backend(
        "mdtraj", "MDTraj", "workflows",
        (
            "calculate_trajectory_rmsd", "calculate_contacts",
            "calculate_dihedral_distribution",
            "cluster_trajectory",
        ),
        "Trajectory I/O and explicit geometric analyses using atom/residue indices supplied by the Agent.",
        modules=("mdtraj", "numpy"), conda=("mdtraj", "numpy"),
        required_settings={
            "calculate_trajectory_rmsd": ("atom_indices", "reference_frame"),
            "calculate_contacts": ("scheme", "periodic", "soft_min"),
            "calculate_dihedral_distribution": ("periodic",),
            "cluster_trajectory": (
                "atom_indices", "frame_stride", "rmsd_cutoff_angstrom", "max_clusters",
            ),
        },
    ),
    _backend(
        "plumed", "PLUMED", "md", ("evaluate_collective_variables",),
        "PLUMED driver evaluation of supplied collective-variable definitions; optional action_settings box_angstrom, timestep_ps, and trajectory_stride provide explicit metadata when the trajectory does not contain it.",
        executables=("plumed",),
        environment=("CSB_PLUMED_COMMAND",), conda=("plumed",),
    ),
    _backend(
        "kinbot", "KinBot", "kinbot",
        ("explore_reaction_network",),
        "KinBot 2.2.2 full-PES orchestration from one explicit JSON protocol, including patched local asynchronous execution and current ASE/NWChem compatibility.",
        modules=("kinbot", "sella"), executables=("pes",),
        environment=("CSB_KINBOT_PES_COMMAND", "CSB_NWCHEM_COMMAND"),
        pip=("kinbot=2.2.2", "sella=2.5.0"),
        install_notes="Apply chemistry_toolbox/patches/kinbot-v2.2.2-local-nwchem.patch to official tag 2.2.2 before installation.",
        required_settings={
            "explore_reaction_network": (
                "maximum_returned_reactions", "require_pes_done",
                "sella_force_threshold_ev_per_angstrom", "sella_max_steps",
                "imaginary_frequency_threshold_cm1",
            ),
        },
        validation_levels={"explore_reaction_network": "real_pes_smoke"},
    ),
    _backend(
        "vasp", "VASP", "vasp",
        (),
        "Locally licensed VASP 6.3.2 periodic calculations with explicit POTCAR ResourceRefs, INCAR controls, k-point mesh, and convergence settings.",
        executables=("vasp_std",), environment=("CSB_VASP_COMMAND",),
        license_class="commercial_license",
        data_resources=(
            "One explicit POTCAR ResourceRef or workspace ArtifactRef per element; five operator-supplied production families expose exact directory-name variants and no family or variant is selected automatically",
        ),
        install_notes=(
            "VASP 6.3.2 was built locally from the operator-provided source. "
            "The operator-supplied local POTCAR archive is registered as five explicit variant collections; treat it as licensed, non-redistributable data."
        ),
        method_schema={
            "pseudopotentials": "element -> resource://<VASP family id>/<exact variant directory> or workspace ArtifactRef",
            "encut_ev": "explicit plane-wave cutoff in eV",
            "k_points": "{grid:[nx,ny,nz], shift:[sx,sy,sz]}",
            "kpoint_scheme": "gamma or monkhorst-pack",
            "precision": "explicit VASP PREC value",
            "algorithm": "explicit VASP ALGO value",
            "ismear": "explicit integer ISMEAR",
            "sigma_ev": "explicit SIGMA in eV",
            "spin_polarized": "explicit boolean selecting ISPIN=1/2",
            "real_space_projection": "explicit LREAL boolean or Auto",
            "xc_family": "lda, pbe, pbesol, scan, or r2scan",
            "initial_magnetic_moments": "optional one value per atom",
            "electron_count": "optional explicit NELECT",
            "additional_incar": "optional explicit extra INCAR mapping; relaxation-semantic keys are protected",
        },
    ),
    _backend(
        "pubchem", "PubChem PUG REST", "services",
        (
            "search_compounds", "resolve_chemical_identity",
            "retrieve_compound_properties", "retrieve_compound_structure", "search_similar_compounds",
            "search_substructures",
        ),
        "PubChem compound lookup through PubChemPy/PUG REST.", modules=("pubchempy",), pip=("pubchempy==1.0.5",),
        required_settings={
            "resolve_chemical_identity": ("require_unique",),
            "retrieve_compound_properties": ("properties", "max_records"),
            "retrieve_compound_structure": (
                "record_type", "hydrogen_policy", "max_records", "require_unique",
            ),
            "search_similar_compounds": ("threshold", "max_records"),
            "search_substructures": ("max_records", "match_stereo"),
        },
        install_notes=(
            "Live PUG REST access uses cross-worker rate limiting and bounded retries. Optional mechanical "
            "controls are max_retries, retry_backoff_seconds, minimum_request_interval_seconds, "
            "max_poll_attempts, and poll_interval_seconds. Request timeout is evaluator-controlled. "
            "Existing proxy variables take priority over CSB_PUBCHEM_PROXY_URL. No alternate data "
            "source is selected implicitly."
        ),
    ),
    _backend(
        "ccdc", "CCDC/CSD crystal-structure connector", "workflows",
        ("retrieve_crystal_structure",),
        "Parse an explicit CIF export or <record_id>.cif in a sandbox-visible CCDC_CIF_ROOT with pymatgen. No online record lookup.",
        modules=("pymatgen",), environment=("CCDC_CIF_ROOT",),
        data_resources=("Local CIF export",),
        license_class="commercial_license",
        install_notes=(
            "Supply query.cif_path in the workspace or stage <record_id>.cif under CCDC_CIF_ROOT. "
            "The CSD database is not redistributed."
        ),
        required_inputs={"retrieve_crystal_structure": ("query",)},
        required_settings={"retrieve_crystal_structure": ("component_policy", "hydrogen_policy")},
        allowed_settings={
            "retrieve_crystal_structure": {
                "component_policy": ("full_crystal",),
                "hydrogen_policy": ("as_deposited",),
            }
        },
        validation_levels={"retrieve_crystal_structure": "record_or_cif_parse"},
    ),
)
