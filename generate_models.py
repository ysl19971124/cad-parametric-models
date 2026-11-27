#!/usr/bin/env python3
"""
Parametric Model Generator using build123d and OpenCASCADE
Generates:
1. cad_part_100x50x20_hole.step (ISO 10303-21 AP214 B-Rep Solid)
2. cad_part_100x50x20_hole.stp
3. cad_part_100x50x20_hole.stl (Binary 3D mesh)
"""

from build123d import *

def build():
    print("Generating parametric CAD model (100x50x20mm with Ø20mm hole)...")
    with BuildPart() as p:
        Box(100, 50, 20)
        Hole(radius=10, depth=20)
    
    part = p.part
    print(f"B-Rep Topology: {len(part.faces())} faces, Volume: {part.volume:.2f} mm^3")
    
    export_step(part, "cad_part_100x50x20_hole.step")
    export_step(part, "cad_part_100x50x20_hole.stp")
    export_stl(part, "cad_part_100x50x20_hole.stl")
    print("Exported: .step, .stp, .stl successfully!")

if __name__ == "__main__":
    build()
