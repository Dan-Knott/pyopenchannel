"""
RVF (Rapidly Varied Flow) Module - PyOpenChannel

Author: Alexius Academia
Email: alexius.sayco.academia@gmail.com

This module provides comprehensive analysis tools for rapidly varied flow
conditions where flow depth changes rapidly over short distances.

Key Features:
- Hydraulic jump analysis (all types)
- Shock wave and surge analysis
- Automatic GVF-RVF transition detection
- Energy-momentum balance methods
- Professional design recommendations

Components:
- RVFSolver: Core solver for rapid flow transitions
- HydraulicJump: Comprehensive jump analysis
- ShockWave: Wave propagation analysis
- RVFAnalyzer: High-level analysis tools
"""

# Core RVF components
from .core import (
    FVMProfile,
    JumpType,
    RVFAnalyzer,
    RVFRegime,
    RVFResult,
    RVFSolver,
    ShockProperties,
    TransitionType,
)

# Gate flow components
from .gates import (
    CavitationRisk,
    FlowCondition,
    GateFlowAnalyzer,
    GateFlowProfile,
    GateFlowResult,
    GateFlowSolver,
    GateGeometry,
    GateType,
)

# Weir flow components
from .weirs import (
    AerationLevel,
    WeirCondition,
    WeirFlowAnalyzer,
    WeirFlowProfile,
    WeirFlowResult,
    WeirFlowSolver,
    WeirGeometry,
    WeirType,
)


# Version info
__version__ = "0.5.0-dev"

# Public API
__all__ = [
    "AerationLevel",
    "CavitationRisk",
    "FVMProfile",
    "FlowCondition",
    "GateFlowAnalyzer",
    "GateFlowProfile",
    "GateFlowResult",
    # Gate flow classes
    "GateFlowSolver",
    "GateGeometry",
    "GateType",
    "JumpType",
    "RVFAnalyzer",
    # Enums
    "RVFRegime",
    "RVFResult",
    # Core classes
    "RVFSolver",
    # Data structures
    "ShockProperties",
    "TransitionType",
    "WeirCondition",
    "WeirFlowAnalyzer",
    "WeirFlowProfile",
    "WeirFlowResult",
    # Weir flow classes
    "WeirFlowSolver",
    "WeirGeometry",
    "WeirType",
]
