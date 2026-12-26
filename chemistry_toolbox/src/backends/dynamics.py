"""Molecular-dynamics propagation and trajectory-analysis actions."""

from __future__ import annotations

import math
from pathlib import Path
from typing import Any

from ..actions.molecular_dynamics import ACTION_SPECS
from .common import (
    system_mapping,
    command_artifacts,
    external_failure,
    module_version,
    output_directory,
    partial_success,
    relative_workspace_path,
    request_parts,
    resolve_input_file,
    run_external,
    success,
    unavailable,
    unsupported,
)


ACTIONS = {action.id for action in ACTION_SPECS}


def _gromacs_dynamics_mdp(method: dict[str, Any], settings: dict[str, Any]) -> dict[str, Any]:
    ensemble = str(settings["ensemble"]).upper()
    if ensemble not in {"NVE", "NVT", "NPT"}:
        raise ValueError("ensemble must be NVE, NVT, or NPT")
    if ensemble == "NPT" and "pressure_bar" not in settings:
        raise ValueError("NPT propagation requires pressure_bar")
    steps = int(settings["steps"])
    interval = int(settings["report_interval"])
    if interval < 1 or interval > steps:
        raise ValueError("report_interval must be between 1 and steps")
    mdp: dict[str, Any] = {
        "integrator": "md",
        "dt": float(settings["timestep_fs"]) / 1000.0,
        "nsteps": steps,
        "nstxout-compressed": interval,
        "cutoff-scheme": str(method.get("cutoff_scheme", "Verlet")),
        "continuation": "yes" if bool(settings.get("continuation", False)) else "no",
    }
    if bool(settings["generate_velocities"]):
        if "random_seed" not in settings:
            raise ValueError("generate_velocities=true requires an explicit random_seed")
        mdp.update(
            {
                "gen-vel": "yes",
                "gen-temp": float(settings["temperature_kelvin"]),
                "gen-seed": int(settings["random_seed"]),
            }
        )
    else:
        mdp["gen-vel"] = "no"
    if ensemble in {"NVT", "NPT"}:
        if "temperature_coupling_groups" not in settings:
            raise ValueError("NVT/NPT propagation requires explicit temperature_coupling_groups")
        groups_value = settings["temperature_coupling_groups"]
        if isinstance(groups_value, str):
            groups = groups_value.split()
        else:
            groups = [str(value).strip() for value in groups_value]
        if not groups or any(not group for group in groups):
            raise ValueError("temperature_coupling_groups must contain at least one GROMACS group")
        temperature = float(settings["temperature_kelvin"])
        tau_t = float(settings.get("temperature_coupling_ps", 1.0))
        mdp.update(
            {
                "tcoupl": "V-rescale",
                "tc-grps": " ".join(groups),
                "ref-t": " ".join(str(temperature) for _ in groups),
                "tau-t": " ".join(str(tau_t) for _ in groups),
            }
        )
    else:
        mdp["tcoupl"] = "no"
    if ensemble == "NPT":
        mdp.update(
            {
                "pcoupl": "C-rescale",
                "ref-p": float(settings["pressure_bar"]),
                "tau-p": float(settings.get("pressure_coupling_ps", 5.0)),
                "compressibility": float(settings.get("compressibility_bar_inverse", 4.5e-5)),
            }
        )
    else:
        mdp["pcoupl"] = "no"
    return mdp


def _openmm(action_id: str, request: dict[str, Any]) -> dict[str, Any]:
    import openmm
    from openmm import XmlSerializer, unit
    from openmm.app import DCDReporter, PDBFile, StateDataReporter, Simulation

    inputs, method, settings = request_parts(request)
    system_value = system_mapping(inputs["system"])
    topology_path = resolve_input_file(system_value["topology_path"])
    system_path = resolve_input_file(system_value["system_xml_path"])
    pdb = PDBFile(str(topology_path))
    system = XmlSerializer.deserialize(system_path.read_text(encoding="utf-8"))
    platform_name = method.get("platform")
    platform = openmm.Platform.getPlatformByName(str(platform_name)) if platform_name else None
    properties = {str(key): str(value) for key, value in dict(method.get("platform_properties") or {}).items()}
    directory = output_directory(action_id, "openmm")
    if action_id in {"calculate_force_field_energy", "calculate_force_field_forces"}:
        integrator = openmm.VerletIntegrator(1.0 * unit.femtoseconds)
        simulation = (
            Simulation(pdb.topology, system, integrator, platform, properties)
            if platform else Simulation(pdb.topology, system, integrator)
        )
        simulation.context.setPositions(pdb.positions)
        use_saved_state = bool(settings["use_saved_state"])
        if use_saved_state:
            state_path = system_value.get("state_xml_path")
            if not state_path:
                raise ValueError("use_saved_state=true requires system.state_xml_path")
            saved = XmlSerializer.deserialize(
                resolve_input_file(state_path).read_text(encoding="utf-8")
            )
            simulation.context.setState(saved)
        enforce_periodic = bool(settings["enforce_periodic_box"])
        if action_id == "calculate_force_field_energy":
            state = simulation.context.getState(
                getEnergy=True,
                enforcePeriodicBox=enforce_periodic,
            )
            result = {
                "potential_energy_kj_mol": float(
                    state.getPotentialEnergy().value_in_unit(unit.kilojoule_per_mole)
                ),
                "coordinate_source": "saved_state" if use_saved_state else "topology",
                "enforce_periodic_box": enforce_periodic,
                "particle_count": int(system.getNumParticles()),
            }
        else:
            state = simulation.context.getState(
                getForces=True,
                enforcePeriodicBox=enforce_periodic,
            )
            forces = state.getForces(asNumpy=True).value_in_unit(
                unit.kilojoule_per_mole / unit.nanometer
            )
            result = {
                "forces": forces.tolist(),
                "unit": "kJ/(mol*nm)",
                "coordinate_source": "saved_state" if use_saved_state else "topology",
                "enforce_periodic_box": enforce_periodic,
                "particle_count": int(system.getNumParticles()),
            }
        return success(result, backend_version=getattr(openmm, "__version__", None))
    if action_id == "minimize_system_energy":
        integrator = openmm.VerletIntegrator(1.0 * unit.femtoseconds)
        simulation = Simulation(pdb.topology, system, integrator, platform, properties) if platform else Simulation(pdb.topology, system, integrator)
        simulation.context.setPositions(pdb.positions)
        initial = simulation.context.getState(getEnergy=True).getPotentialEnergy().value_in_unit(unit.kilojoule_per_mole)
        simulation.minimizeEnergy(
            tolerance=float(settings["force_tolerance_kj_mol_nm"]) * unit.kilojoule_per_mole / unit.nanometer,
            maxIterations=int(settings["max_iterations"]),
        )
        state = simulation.context.getState(getEnergy=True, getPositions=True)
        final = state.getPotentialEnergy().value_in_unit(unit.kilojoule_per_mole)
        final_path = directory / "minimized.pdb"
        with final_path.open("w", encoding="utf-8") as handle:
            PDBFile.writeFile(pdb.topology, state.getPositions(), handle)
        # A previous dynamics state would override the minimized positions.
        system_value.pop("state_xml_path", None)
        result = {
            **system_value,
            "topology_path": relative_workspace_path(final_path),
            "initial_potential_energy_kj_mol": float(initial),
            "final_potential_energy_kj_mol": float(final),
            "minimized": True,
        }
    else:
        ensemble = str(settings["ensemble"]).upper()
        temperature = float(settings["temperature_kelvin"])
        timestep = float(settings["timestep_fs"])
        friction = float(settings.get("friction_per_ps", 1.0))
        if ensemble == "NVE":
            integrator = openmm.VerletIntegrator(timestep * unit.femtoseconds)
        elif ensemble in {"NVT", "NPT"}:
            integrator = openmm.LangevinMiddleIntegrator(
                temperature * unit.kelvin,
                friction / unit.picosecond,
                timestep * unit.femtoseconds,
            )
            if ensemble == "NPT":
                if "pressure_bar" not in settings:
                    raise ValueError("NPT propagation requires pressure_bar")
                system.addForce(
                    openmm.MonteCarloBarostat(
                        float(settings["pressure_bar"]) * unit.bar,
                        temperature * unit.kelvin,
                    )
                )
        else:
            raise ValueError("ensemble must be NVE, NVT, or NPT")
        simulation = Simulation(pdb.topology, system, integrator, platform, properties) if platform else Simulation(pdb.topology, system, integrator)
        simulation.context.setPositions(pdb.positions)
        if system_value.get("state_xml_path"):
            state_xml = resolve_input_file(system_value["state_xml_path"]).read_text(encoding="utf-8")
            simulation.context.setState(XmlSerializer.deserialize(state_xml))
        elif bool(settings.get("initialize_velocities", True)):
            simulation.context.setVelocitiesToTemperature(temperature * unit.kelvin, int(settings.get("random_seed", 0)))
        trajectory_path = directory / "trajectory.dcd"
        state_data_path = directory / "state.csv"
        interval = int(settings["report_interval"])
        steps = int(settings["steps"])
        if interval < 1 or interval > steps:
            raise ValueError("report_interval must be between 1 and steps")
        simulation.reporters.append(DCDReporter(str(trajectory_path), interval))
        simulation.reporters.append(
            StateDataReporter(
                str(state_data_path), interval, step=True, time=True, potentialEnergy=True,
                kineticEnergy=True, temperature=True, volume=True, density=True,
                separator=",",
            )
        )
        simulation.step(steps)
        final_state = simulation.context.getState(
            getPositions=True, getVelocities=True, getEnergy=True,
            enforcePeriodicBox=True,
        )
        final_pdb = directory / "final.pdb"
        state_xml_path = directory / "state.xml"
        with final_pdb.open("w", encoding="utf-8") as handle:
            PDBFile.writeFile(pdb.topology, final_state.getPositions(), handle)
        state_xml_path.write_text(XmlSerializer.serialize(final_state), encoding="utf-8")
        result = {
            "trajectory_path": relative_workspace_path(trajectory_path),
            "topology_path": relative_workspace_path(final_pdb),
            "system_xml_path": system_value["system_xml_path"],
            "state_xml_path": relative_workspace_path(state_xml_path),
            "state_data_path": relative_workspace_path(state_data_path),
            "ensemble": ensemble,
            "temperature_kelvin": temperature,
            "pressure_bar": settings.get("pressure_bar"),
            "timestep_fs": timestep,
            "steps": steps,
            "duration_ps": timestep * steps / 1000.0,
        }
    return success(
        result,
        artifact_files=command_artifacts(directory),
        backend_version=getattr(openmm, "__version__", None),
    )


def _gromacs(action_id: str, request: dict[str, Any]) -> dict[str, Any]:
    inputs, method, settings = request_parts(request)
    system = system_mapping(inputs["system"])
    coordinates = resolve_input_file(
        system.get("coordinate_path") or system.get("gromacs_coordinate_path") or system.get("topology_path")
    )
    topology = resolve_input_file(system["gromacs_topology_path"])
    directory = output_directory(action_id, "gromacs")
    mdp_path = directory / "segment.mdp"
    if action_id == "minimize_system_energy":
        mdp = {
            "integrator": "steep",
            "emtol": float(settings["force_tolerance_kj_mol_nm"]),
            "nsteps": int(settings["max_iterations"]),
            "cutoff-scheme": str(method.get("cutoff_scheme", "Verlet")),
        }
    else:
        mdp = _gromacs_dynamics_mdp(method, settings)
    mdp_path.write_text("\n".join(f"{key} = {value}" for key, value in mdp.items()) + "\n", encoding="utf-8")
    tpr = directory / "segment.tpr"
    grompp = run_external(
        executable="gmx", environment_variable="CHEMGRAPH_GROMACS_COMMAND",
        arguments=["grompp", "-f", str(mdp_path), "-c", str(coordinates), "-p", str(topology), "-o", str(tpr), "-maxwarn", "0"],
        directory=directory,
        timeout_seconds=int(request.get("resource_limits", {}).get("walltime_seconds", 86400)),
    )
    (directory / "grompp.stdout.log").write_text(grompp["stdout"], encoding="utf-8")
    (directory / "grompp.stderr.log").write_text(grompp["stderr"], encoding="utf-8")
    if not grompp["available"]:
        return unavailable(grompp["stderr"], install="conda install -c conda-forge gromacs")
    if grompp["returncode"] != 0:
        raise RuntimeError(f"gmx grompp failed: {grompp['stderr'][-2000:]}")
    mdrun = run_external(
        executable="gmx", environment_variable="CHEMGRAPH_GROMACS_COMMAND",
        arguments=["mdrun", "-deffnm", "segment"], directory=directory,
        timeout_seconds=int(request.get("resource_limits", {}).get("walltime_seconds", 86400)),
    )
    (directory / "mdrun.stdout.log").write_text(mdrun["stdout"], encoding="utf-8")
    (directory / "mdrun.stderr.log").write_text(mdrun["stderr"], encoding="utf-8")
    if mdrun["returncode"] != 0:
        raise RuntimeError(f"gmx mdrun failed: {mdrun['stderr'][-2000:]}")
    final_path = directory / "segment.gro"
    trajectory_path = directory / "segment.xtc"
    checkpoint_path = directory / "segment.cpt"
    final_coordinates = relative_workspace_path(final_path) if final_path.is_file() else None
    if action_id == "minimize_system_energy":
        result = {
            **system,
            "coordinate_path": final_coordinates,
            "gromacs_coordinate_path": final_coordinates,
            "minimized": final_path.is_file(),
            "settings": settings,
        }
        complete = final_path.is_file()
    else:
        result = {
            "final_structure_path": final_coordinates,
            "gromacs_coordinate_path": final_coordinates,
            "gromacs_topology_path": system["gromacs_topology_path"],
            "trajectory_path": relative_workspace_path(trajectory_path) if trajectory_path.is_file() else None,
            "checkpoint_path": relative_workspace_path(checkpoint_path) if checkpoint_path.is_file() else None,
            "settings": settings,
        }
        complete = final_path.is_file() and trajectory_path.is_file()
    artifacts = command_artifacts(directory)
    provenance = {"grompp": grompp["command"], "mdrun": mdrun["command"]}
    if not complete:
        return partial_success(
            result,
            artifact_files=artifacts,
            provenance=provenance,
            warnings=["GROMACS completed without all files required by the action's primary result."],
        )
    return success(result, artifact_files=artifacts, provenance=provenance)


def _trajectory_files(inputs: dict[str, Any]) -> tuple[Path, Path]:
    topology = resolve_input_file(inputs["topology"])
    trajectory = resolve_input_file(inputs["trajectory"])
    return topology, trajectory


def _mdanalysis(action_id: str, request: dict[str, Any]) -> dict[str, Any]:
    import MDAnalysis as mda
    import numpy as np

    inputs, _method, settings = request_parts(request)
    topology, trajectory = _trajectory_files(inputs)
    universe = mda.Universe(str(topology), str(trajectory))

    def frame_slice() -> tuple[int, int | None, int]:
        start = int(settings.get("start_frame", 0))
        raw_stop = int(settings.get("stop_frame", -1))
        step = int(settings.get("frame_stride", 1))
        if start < 0 or step < 1:
            raise ValueError("start_frame must be nonnegative and frame_stride must be positive")
        stop = None if raw_stop == -1 else raw_stop
        if stop is not None and stop <= start:
            raise ValueError("stop_frame must be -1 or greater than start_frame")
        return start, stop, step

    if action_id == "calculate_trajectory_rmsd":
        from MDAnalysis.analysis import rms

        selection = str(settings["selection"])
        reference_value = inputs.get("reference")
        reference = mda.Universe(str(resolve_input_file(reference_value))) if reference_value else universe
        analysis = rms.RMSD(universe, reference, select=selection).run()
        array = np.asarray(analysis.results.rmsd)
        result = {"frame": array[:, 0].tolist(), "time_ps": array[:, 1].tolist(), "rmsd_angstrom": array[:, 2].tolist(), "selection": selection}
    elif action_id == "calculate_dihedral_distribution":
        from MDAnalysis.lib.distances import calc_dihedrals

        quartets = np.asarray(inputs["atom_quartets"], dtype=int)
        if quartets.ndim != 2 or quartets.shape[1] != 4 or len(quartets) == 0:
            raise ValueError("atom_quartets must be a non-empty Nx4 integer matrix")
        if quartets.min() < 0 or quartets.max() >= len(universe.atoms):
            raise ValueError("atom_quartets contains an atom index outside the topology")
        values, times = [], []
        for frame in universe.trajectory:
            positions = universe.atoms.positions
            box = frame.dimensions if bool(settings["periodic"]) else None
            values.append(
                calc_dihedrals(
                    positions[quartets[:, 0]], positions[quartets[:, 1]],
                    positions[quartets[:, 2]], positions[quartets[:, 3]], box=box,
                ).tolist()
            )
            times.append(float(frame.time))
        result = {
            "time_ps": times,
            "angles_radian": values,
            "angles_degree": np.degrees(np.asarray(values, dtype=float)).tolist(),
            "atom_quartets": quartets.tolist(),
        }
    elif action_id == "calculate_hydrogen_bonds":
        from MDAnalysis.analysis.hydrogenbonds.hbond_analysis import HydrogenBondAnalysis

        start, stop, step = frame_slice()
        between = inputs.get("between_selections")
        if between is not None:
            if not isinstance(between, list) or not between:
                raise ValueError("between_selections must be a non-empty pair or list of selection pairs")
            if all(isinstance(item, str) for item in between):
                if len(between) != 2:
                    raise ValueError("between_selections pair must contain exactly two selections")
            elif not all(
                isinstance(item, (list, tuple))
                and len(item) == 2
                and all(isinstance(selection, str) for selection in item)
                for item in between
            ):
                raise ValueError("between_selections must contain two-string selection pairs")
        analysis = HydrogenBondAnalysis(
            universe,
            donors_sel=str(settings["donor_selection"]),
            hydrogens_sel=str(settings["hydrogen_selection"]),
            acceptors_sel=str(settings["acceptor_selection"]),
            between=between,
            d_h_cutoff=float(settings["donor_hydrogen_cutoff_angstrom"]),
            d_a_cutoff=float(settings["donor_acceptor_cutoff_angstrom"]),
            d_h_a_angle_cutoff=float(settings["angle_cutoff_degrees"]),
            update_selections=bool(settings["update_selections"]),
        ).run(start=start, stop=stop, step=step)
        raw_events = np.asarray(analysis.results.hbonds, dtype=float)
        if raw_events.size == 0:
            raw_events = np.empty((0, 6), dtype=float)
        maximum = int(settings["max_events"])
        if maximum < 1 or maximum > 1_000_000:
            raise ValueError("max_events must be between 1 and 1000000")
        events = [
            {
                "frame": int(row[0]),
                "donor_atom_index": int(row[1]),
                "hydrogen_atom_index": int(row[2]),
                "acceptor_atom_index": int(row[3]),
                "donor_acceptor_distance_angstrom": float(row[4]),
                "donor_hydrogen_acceptor_angle_degrees": float(row[5]),
            }
            for row in raw_events[:maximum]
        ]
        triples = raw_events[:, 1:4].astype(int) if len(raw_events) else np.empty((0, 3), dtype=int)
        unique, counts = (
            np.unique(triples, axis=0, return_counts=True)
            if len(triples) else (np.empty((0, 3), dtype=int), np.empty(0, dtype=int))
        )
        result = {
            "events": events,
            "event_count": int(len(raw_events)),
            "events_truncated": len(raw_events) > maximum,
            "time_ps": np.asarray(analysis.times, dtype=float).tolist(),
            "counts_by_frame": np.asarray(analysis.count_by_time(), dtype=int).tolist(),
            "bond_occupancies": [
                {
                    "donor_atom_index": int(pair[0]),
                    "hydrogen_atom_index": int(pair[1]),
                    "acceptor_atom_index": int(pair[2]),
                    "observed_frame_count": int(count),
                }
                for pair, count in zip(unique, counts)
            ],
            "selections": {
                "donor": str(settings["donor_selection"]),
                "hydrogen": str(settings["hydrogen_selection"]),
                "acceptor": str(settings["acceptor_selection"]),
                "between": between,
            },
            "cutoffs": {
                "donor_hydrogen_angstrom": float(settings["donor_hydrogen_cutoff_angstrom"]),
                "donor_acceptor_angstrom": float(settings["donor_acceptor_cutoff_angstrom"]),
                "angle_degrees": float(settings["angle_cutoff_degrees"]),
            },
        }
        if len(raw_events) > maximum:
            return partial_success(
                result,
                backend_version=module_version("MDAnalysis"),
                warnings=["Hydrogen-bond event records were truncated at max_events; aggregate counts are complete."],
            )
    else:
        return unsupported(f"MDAnalysis does not implement {action_id}")
    return success(result, backend_version=module_version("MDAnalysis"))


def _mdtraj(action_id: str, request: dict[str, Any]) -> dict[str, Any]:
    import mdtraj as md
    import numpy as np

    inputs, _method, settings = request_parts(request)
    topology, trajectory = _trajectory_files(inputs)
    value = md.load(str(trajectory), top=str(topology))
    time_ps = np.asarray(value.time, dtype=float).tolist()
    if action_id == "calculate_trajectory_rmsd":
        indices = np.asarray(settings["atom_indices"], dtype=int)
        if indices.ndim != 1 or len(indices) == 0:
            raise ValueError("atom_indices must be a non-empty integer list")
        reference_value = inputs.get("reference")
        reference = md.load(str(resolve_input_file(reference_value)), top=str(topology)) if reference_value else value
        frame = int(settings["reference_frame"])
        if frame < 0 or frame >= reference.n_frames:
            raise ValueError("reference_frame is outside the reference trajectory")
        rmsd_nm = md.rmsd(value, reference, frame=frame, atom_indices=indices)
        result = {
            "time_ps": time_ps,
            "rmsd_angstrom": (np.asarray(rmsd_nm) * 10.0).tolist(),
            "atom_indices": indices.tolist(),
            "reference_frame": frame,
        }
    elif action_id == "calculate_contacts":
        pairs = np.asarray(inputs["residue_pairs"], dtype=int)
        if pairs.ndim != 2 or pairs.shape[1] != 2 or len(pairs) == 0:
            raise ValueError("residue_pairs must be a non-empty Nx2 integer matrix")
        distances, returned_pairs = md.compute_contacts(
            value,
            contacts=pairs,
            scheme=str(settings["scheme"]),
            periodic=bool(settings["periodic"]),
            soft_min=bool(settings["soft_min"]),
            soft_min_beta=float(settings.get("soft_min_beta", 20.0)),
        )
        result = {
            "time_ps": time_ps,
            "distance_angstrom": (np.asarray(distances) * 10.0).tolist(),
            "residue_pairs": np.asarray(returned_pairs, dtype=int).tolist(),
            "scheme": str(settings["scheme"]),
        }
    elif action_id == "calculate_dihedral_distribution":
        quartets = np.asarray(inputs["atom_quartets"], dtype=int)
        if quartets.ndim != 2 or quartets.shape[1] != 4 or len(quartets) == 0:
            raise ValueError("atom_quartets must be a non-empty Nx4 integer matrix")
        angles = md.compute_dihedrals(value, quartets, periodic=bool(settings["periodic"]))
        result = {
            "time_ps": time_ps,
            "angles_radian": np.asarray(angles, dtype=float).tolist(),
            "angles_degree": np.degrees(np.asarray(angles, dtype=float)).tolist(),
            "atom_quartets": quartets.tolist(),
        }
    elif action_id == "cluster_trajectory":
        indices = np.asarray(settings["atom_indices"], dtype=int)
        if indices.ndim != 1 or len(indices) == 0:
            raise ValueError("atom_indices must be a non-empty integer list")
        if indices.min() < 0 or indices.max() >= value.n_atoms:
            raise ValueError("atom_indices contains an index outside the trajectory topology")
        stride = int(settings["frame_stride"])
        maximum = int(settings["max_clusters"])
        cutoff_angstrom = float(settings["rmsd_cutoff_angstrom"])
        if stride < 1:
            raise ValueError("frame_stride must be positive")
        if maximum < 1 or maximum > 10000:
            raise ValueError("max_clusters must be between 1 and 10000")
        if not np.isfinite(cutoff_angstrom) or cutoff_angstrom <= 0:
            raise ValueError("rmsd_cutoff_angstrom must be positive and finite")
        frame_indices = np.arange(0, value.n_frames, stride, dtype=int)
        sampled = value.slice(frame_indices, copy=True)
        cutoff_nm = cutoff_angstrom / 10.0
        unassigned = set(range(sampled.n_frames))
        leaders: list[int] = []
        while unassigned and len(leaders) < maximum:
            leader = min(unassigned)
            leaders.append(leader)
            distances = np.asarray(
                md.rmsd(sampled, sampled, frame=leader, atom_indices=indices), dtype=float
            )
            assigned_now = [index for index in unassigned if distances[index] <= cutoff_nm]
            unassigned.difference_update(assigned_now)
        distance_matrix = np.vstack(
            [
                np.asarray(md.rmsd(sampled, sampled, frame=leader, atom_indices=indices), dtype=float)
                for leader in leaders
            ]
        )
        assignments = np.argmin(distance_matrix, axis=0)
        assigned_distances = distance_matrix[assignments, np.arange(sampled.n_frames)]
        sizes = [int(np.sum(assignments == index)) for index in range(len(leaders))]
        result = {
            "sampled_frame_indices": frame_indices.tolist(),
            "cluster_assignments": assignments.astype(int).tolist(),
            "representative_frame_indices": [int(frame_indices[index]) for index in leaders],
            "cluster_sizes": sizes,
            "cluster_count": len(leaders),
            "atom_indices": indices.tolist(),
            "frame_stride": stride,
            "rmsd_cutoff_angstrom": cutoff_angstrom,
            "assigned_rmsd_angstrom": (assigned_distances * 10.0).tolist(),
            "assignments_exceeding_cutoff": int(np.sum(assigned_distances > cutoff_nm)),
            "max_clusters_reached": bool(unassigned),
        }
    else:
        return unsupported(f"MDTraj does not implement {action_id}")
    return success(result, backend_version=module_version("mdtraj"))


def _plumed(request: dict[str, Any]) -> dict[str, Any]:
    inputs, _method, settings = request_parts(request)
    trajectory = resolve_input_file(inputs["trajectory"])
    topology = resolve_input_file(inputs["topology"])
    definitions = inputs["collective_variables"]
    if not isinstance(definitions, list) or not definitions:
        raise ValueError("collective_variables must be a non-empty list")
    allowed = {"DISTANCE", "ANGLE", "TORSION", "COORDINATION", "RMSD", "GYRATION"}
    lines = []
    labels = []
    for index, definition in enumerate(definitions):
        label = str(definition.get("label") or f"cv{index + 1}")
        kind = str(definition["type"]).upper()
        if kind not in allowed:
            raise ValueError(f"Unsupported PLUMED collective-variable type: {kind}")
        arguments = []
        for key, value in definition.items():
            if key in {"label", "type"}:
                continue
            if not key.replace("_", "").isalnum():
                raise ValueError(f"Invalid PLUMED argument name: {key}")
            if isinstance(value, list):
                value = ",".join(str(item) for item in value)
            arguments.append(f"{key.upper()}={value}")
        lines.append(f"{label}: {kind} {' '.join(arguments)}")
        labels.append(label)
    lines.append(f"PRINT ARG={','.join(labels)} FILE=collective_variables.dat STRIDE={int(settings.get('stride', 1))}")
    directory = output_directory("evaluate_collective_variables", "plumed")
    input_path = directory / "plumed.dat"
    input_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    suffix = trajectory.suffix.lower()
    flag = {".xtc": "--mf_xtc", ".trr": "--mf_trr", ".dcd": "--mf_dcd", ".xyz": "--ixyz"}.get(suffix)
    if flag is None:
        raise ValueError(f"Unsupported PLUMED trajectory format: {suffix}")
    arguments = ["driver", "--plumed", str(input_path), flag, str(trajectory), "--pdb", str(topology)]
    box = settings.get("box_angstrom")
    if box is not None:
        if not isinstance(box, (list, tuple)) or len(box) not in {3, 9}:
            raise ValueError("box_angstrom must contain 3 orthorhombic or 9 triclinic values")
        values = [float(value) for value in box]
        if any(not math.isfinite(value) for value in values) or any(
            value <= 0 for value in values[:3]
        ):
            raise ValueError("box_angstrom must contain finite positive cell lengths")
        arguments.extend(["--box", ",".join(f"{value:.12g}" for value in values)])
    if settings.get("timestep_ps") is not None:
        timestep = float(settings["timestep_ps"])
        if not math.isfinite(timestep) or timestep <= 0:
            raise ValueError("timestep_ps must be positive and finite")
        arguments.extend(["--timestep", f"{timestep:.12g}"])
    if settings.get("trajectory_stride") is not None:
        trajectory_stride = int(settings["trajectory_stride"])
        if trajectory_stride < 1:
            raise ValueError("trajectory_stride must be positive")
        arguments.extend(["--trajectory-stride", str(trajectory_stride)])
    completed = run_external(
        executable="plumed", environment_variable="CHEMGRAPH_PLUMED_COMMAND",
        arguments=arguments,
        directory=directory,
        timeout_seconds=int(request.get("resource_limits", {}).get("walltime_seconds", 86400)),
    )
    (directory / "stdout.log").write_text(completed["stdout"], encoding="utf-8")
    (directory / "stderr.log").write_text(completed["stderr"], encoding="utf-8")
    if not completed["available"]:
        return unavailable(completed["stderr"], install="conda install -c conda-forge plumed")
    if completed["returncode"] != 0:
        raise external_failure(completed, directory, "PLUMED")
    data_path = directory / "collective_variables.dat"
    valid_rows = invalid_rows = 0
    if data_path.is_file():
        with data_path.open(encoding="utf-8", errors="replace") as stream:
            for line in stream:
                if not line.strip() or line.lstrip().startswith("#"):
                    continue
                try:
                    row = [float(v) for v in line.split()]
                    valid = len(row) == len(labels) + 1 and all(math.isfinite(v) for v in row)
                except ValueError:
                    valid = False
                valid_rows += int(valid)
                invalid_rows += int(not valid)
    if not valid_rows:
        raise external_failure(completed, directory, "PLUMED",
                               message="PLUMED completed without parseable data in collective_variables.dat")
    result = {"data_path": relative_workspace_path(data_path), "collective_variables": labels,
              "data_row_count": valid_rows, "unparsed_row_count": invalid_rows}
    if invalid_rows:
        return partial_success(result, artifact_files=command_artifacts(directory), provenance={"command": completed["command"]},
                               warnings=["Some PLUMED data rows were invalid; inspect the saved data file."])
    return success(result, artifact_files=command_artifacts(directory), provenance={"command": completed["command"]})


def execute(action_id: str, backend_id: str, request: dict[str, Any]) -> dict[str, Any]:
    if backend_id == "openmm":
        return _openmm(action_id, request)
    if backend_id == "gromacs":
        return _gromacs(action_id, request)
    if backend_id == "mdanalysis":
        return _mdanalysis(action_id, request)
    if backend_id == "mdtraj":
        return _mdtraj(action_id, request)
    if backend_id == "plumed":
        return _plumed(request)
    return unsupported(f"Unsupported dynamics action/backend combination: {action_id}/{backend_id}")
