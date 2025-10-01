"""
File: openchannel/__init__.py

Date: 2025-08-17

PyOpenChannel - A Python library for open channel flow analysis and design.

This library provides tools for:
- Geometric analysis of open channel cross-sections
- Hydraulic calculations (normal depth, critical depth, etc.)
- Flow analysis and design
- Energy and momentum calculations
- Gradually varied flow analysis
"""

__version__ = "0.4.0"
__author__ = "Alexius Academia"
__email__ = "alexius.sayco.academia@gmail.com"

# Core imports for easy access
from .constants import CONVERSION_FACTORS, GRAVITY, KINEMATIC_VISCOSITY, WATER_DENSITY
from .design import ChannelDesigner, EconomicSections, OptimalSections
from .exceptions import (
    ConvergenceError,
    InvalidFlowConditionError,
    InvalidGeometryError,
    PyOpenChannelError,
)
from .flow_analysis import (
    CriticalFlow,
    EnergyEquation,
    GraduallyVariedFlow,
    MomentumEquation,
    UniformFlow,
)
from .geometry import (
    CircularChannel,
    ParabolicChannel,
    RectangularChannel,
    TrapezoidalChannel,
    TriangularChannel,
)
from .gvf import (
    AnalysisResult,
    AnalysisType,
    BoundaryType,
    BridgeAnalysis,
    ChannelTransition,
    ChuteAnalysis,
    DamAnalysis,
    DesignCriteria,
    FlowRegime,
    GVFEquation,
    GVFResult,
    GVFSolver,
    ProfileAnalyzer,
    ProfileCharacteristics,
    ProfileClassifier,
    ProfilePoint,
    ProfileType,
    SlopeType,
    WaterSurfaceProfile,
)
from .hydraulics import (
    ChezyEquation,
    CriticalDepth,
    HydraulicRadius,
    ManningEquation,
    NormalDepth,
)

# RVF (Rapidly Varied Flow) Components
from .rvf import (
    AerationLevel,
    CavitationRisk,
    FlowCondition,
    FVMProfile,
    GateFlowAnalyzer,
    GateFlowProfile,
    GateFlowResult,
    GateFlowSolver,
    GateGeometry,
    GateType,
    JumpType,
    RVFAnalyzer,
    RVFRegime,
    RVFResult,
    RVFSolver,
    ShockProperties,
    TransitionType,
    WeirCondition,
    WeirFlowAnalyzer,
    WeirFlowProfile,
    WeirFlowResult,
    WeirFlowSolver,
    WeirGeometry,
    WeirType,
)

# Spillway Utilities (Rigorous Analysis)
from .spillway_utils import (
    create_wes_standard_spillway,
    NapeTrajectory,
    OgeeSpillway,
    SpillwayFlowProfile,
    SpillwayGeometry,
    SpillwayHydraulics,
    SpillwayType,
    WESStandard,
)
from .units import (
    cfs_to_cms,
    cms_to_cfs,
    cms_to_gpm,
    ft_to_m,
    get_gravity,
    get_manning_factor,
    get_unit_system,
    gpm_to_cms,
    m_to_ft,
    set_unit_system,
    UnitConverter,
    Units,
    UnitSystem,
)


__all__ = [
    # Geometry classes
    "RectangularChannel",
    "TrapezoidalChannel",
    "TriangularChannel",
    "CircularChannel",
    "ParabolicChannel",
    # Hydraulics classes
    "ManningEquation",
    "ChezyEquation",
    "HydraulicRadius",
    "CriticalDepth",
    "NormalDepth",
    # Flow analysis classes
    "UniformFlow",
    "CriticalFlow",
    "GraduallyVariedFlow",
    "EnergyEquation",
    "MomentumEquation",
    # Design classes
    "ChannelDesigner",
    "OptimalSections",
    "EconomicSections",
    # Constants
    "GRAVITY",
    "WATER_DENSITY",
    "KINEMATIC_VISCOSITY",
    "CONVERSION_FACTORS",
    # Exceptions
    "PyOpenChannelError",
    "InvalidGeometryError",
    "ConvergenceError",
    "InvalidFlowConditionError",
    # Units
    "Units",
    "UnitSystem",
    "UnitConverter",
    "set_unit_system",
    "get_unit_system",
    "get_gravity",
    "get_manning_factor",
    "ft_to_m",
    "m_to_ft",
    "cfs_to_cms",
    "cms_to_cfs",
    "gpm_to_cms",
    "cms_to_gpm",
    # GVF (Gradually Varied Flow)
    "GVFSolver",
    "GVFEquation",
    "GVFResult",
    "ProfilePoint",
    "BoundaryType",
    "FlowRegime",
    "ProfileType",
    "ProfileClassifier",
    "WaterSurfaceProfile",
    "ProfileAnalyzer",
    "SlopeType",
    "ProfileCharacteristics",
    # GVF Applications
    "DamAnalysis",
    "BridgeAnalysis",
    "ChuteAnalysis",
    "ChannelTransition",
    "AnalysisResult",
    "AnalysisType",
    "DesignCriteria",
    # RVF Components
    "RVFSolver",
    "RVFAnalyzer",
    "RVFResult",
    "RVFRegime",
    "JumpType",
    "TransitionType",
    "ShockProperties",
    "FVMProfile",
    # Gate Flow Components
    "GateFlowSolver",
    "GateFlowAnalyzer",
    "GateFlowResult",
    "GateFlowProfile",
    "GateGeometry",
    "GateType",
    "FlowCondition",
    "CavitationRisk",
    # Weir Flow Components
    "WeirFlowSolver",
    "WeirFlowAnalyzer",
    "WeirFlowResult",
    "WeirFlowProfile",
    "WeirGeometry",
    "WeirType",
    "WeirCondition",
    "AerationLevel",
    # Spillway Utilities
    "OgeeSpillway",
    "SpillwayHydraulics",
    "SpillwayGeometry",
    "NapeTrajectory",
    "SpillwayFlowProfile",
    "SpillwayType",
    "WESStandard",
    "create_wes_standard_spillway",
]


def main() -> None:
    """Main entry point for the package."""
    print("PyOpenChannel - Open Channel Flow Analysis Library")
    print(f"Version: {__version__}")
    print("Use 'import pyopenchannel' to get started!")
