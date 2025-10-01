"""
File: numerical/fvm/__init__.py
Author: Alexius Academia
Date: 2025-08-17

Finite Volume Method (FVM) implementation for PyOpenChannel.

This module provides high-accuracy FVM solvers for rapidly varied flow
analysis, particularly hydraulic jumps and shock-dominated flows.

Features:
- 1D shallow water equation solver
- Shock-capturing numerical schemes (Roe, HLL, HLLC)
- Adaptive mesh refinement
- Conservative formulation
- Professional-grade accuracy

Applications:
- Detailed hydraulic jump analysis
- Pressure distribution for structure design
- Velocity profiles for scour analysis
- Turbulence modeling
- Air entrainment analysis
"""

from .boundary import (
    BoundaryCondition,
    BoundaryData,
    BoundaryManager,
    BoundaryType,
    CriticalBC,
    DirichletBC,
    InletBC,
    NeumannBC,
    OutletBC,
    RatingCurveBC,
    ReflectiveBC,
    TransmissiveBC,
)
from .core import (
    ConservativeVariables,
    FluxVector,
    FVMCell,
    FVMGrid,
    FVMResult,
    FVMScheme,
    SourceTerms,
)
from .grid import AdaptiveGrid, GridQualityMetrics, GridRefinement, UniformGrid
from .schemes import HLLCScheme, HLLScheme, LaxFriedrichsScheme, RoeScheme
from .solver import (
    ConvergenceCriteria,
    FVMSolver,
    ShallowWaterSolver,
    SolutionMonitor,
    SolutionStatus,
    TimeIntegrationMethod,
    TimeIntegrator,
)
from .validation import (
    AnalyticalSolution,
    ConvergenceStudy,
    DamBreakSolution,
    ErrorMetrics,
    ManufacturedSolution,
    RiemannProblemSolution,
    SteadyUniformFlowSolution,
    ValidationCase,
    ValidationResult,
    ValidationSuite,
)


__all__ = [
    "AdaptiveGrid",
    # Validation
    "AnalyticalSolution",
    # Boundary conditions
    "BoundaryCondition",
    "BoundaryData",
    "BoundaryManager",
    "BoundaryType",
    "ConservativeVariables",
    "ConvergenceCriteria",
    "ConvergenceStudy",
    "CriticalBC",
    "DamBreakSolution",
    "DirichletBC",
    "ErrorMetrics",
    "FVMCell",
    # Core classes
    "FVMGrid",
    "FVMResult",
    "FVMScheme",
    # Solvers
    "FVMSolver",
    "FluxVector",
    "GridQualityMetrics",
    "GridRefinement",
    "HLLCScheme",
    "HLLScheme",
    "InletBC",
    "LaxFriedrichsScheme",
    "ManufacturedSolution",
    "NeumannBC",
    "OutletBC",
    "RatingCurveBC",
    "ReflectiveBC",
    "RiemannProblemSolution",
    # Numerical schemes
    "RoeScheme",
    "ShallowWaterSolver",
    "SolutionMonitor",
    "SolutionStatus",
    "SourceTerms",
    "SteadyUniformFlowSolution",
    "TimeIntegrationMethod",
    "TimeIntegrator",
    "TransmissiveBC",
    # Grid management
    "UniformGrid",
    "ValidationCase",
    "ValidationResult",
    "ValidationSuite",
]
