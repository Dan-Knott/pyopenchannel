"""
File: gvf/__init__.py
Author: Alexius Academia
Date: 2025-08-17

Gradually Varied Flow (GVF) analysis module.

This module provides comprehensive tools for gradually varied flow analysis:
- GVF differential equation solver
- Water surface profile computation
- Profile classification (M1, M2, S1, S2, etc.)
- Backwater analysis
- Critical depth transitions
- Dam and bridge hydraulics
- Channel transitions

The core GVF equation solved is:
dy/dx = (S₀ - Sf) / (1 - Fr²)

Where:
- y = flow depth
- x = distance along channel
- S₀ = channel slope
- Sf = friction slope (from Manning's equation)
- Fr = Froude number

Applications:
- Dam backwater analysis
- Bridge hydraulics
- Channel design
- Flood routing
- Environmental flow analysis
"""

# Applications (to be implemented)
from .applications import (
    AnalysisResult,
    AnalysisType,
    BridgeAnalysis,
    ChannelTransition,
    ChuteAnalysis,
    DamAnalysis,
    DesignCriteria,
)
from .profiles import (
    ProfileAnalyzer,
    ProfileCharacteristics,
    ProfileClassifier,
    ProfileType,
    SlopeType,
    WaterSurfaceProfile,
)
from .solver import (
    BoundaryType,
    FlowRegime,
    GVFEquation,
    GVFResult,
    GVFSolver,
    ProfilePoint,
)


__all__ = [
    "AnalysisResult",
    "AnalysisType",
    "BoundaryType",
    "BridgeAnalysis",
    "ChannelTransition",
    "ChuteAnalysis",
    # Applications
    "DamAnalysis",
    "DesignCriteria",
    "FlowRegime",
    "GVFEquation",
    "GVFResult",
    # Core GVF solver
    "GVFSolver",
    "ProfileAnalyzer",
    "ProfileCharacteristics",
    "ProfileClassifier",
    "ProfilePoint",
    # Profile analysis
    "ProfileType",
    "SlopeType",
    "WaterSurfaceProfile",
]
