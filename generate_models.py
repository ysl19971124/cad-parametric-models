#!/usr/bin/env python3
"""
Parametric Model Generator using build123d and OpenCASCADE
Generates:
1. cad_part_100x50x20_hole.step (ISO 10303-21 AP214 B-Rep Solid)
2. cad_part_100x50x20_hole.stp
3. cad_part_100x50x20_hole.stl (Binary 3D mesh)
"""

import os
from build123d import *

def build():
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    print("Generating parametric CAD model (100x50x20mm with Ø20mm hole)...")
    
    with BuildPart() as p:
        Box(100, 50, 20, align=(Align.CENTER, Align.CENTER, Align.MIN))
        Hole(radius=10)
    
    part = p.part
    print(f"B-Rep Topology: {len(part.faces())} faces, Volume: {part.volume:.2f} mm^3")
    print(f"Bounding Box: {part.bounding_box()}")
    
    step_path = os.path.join(repo_dir, "cad_part_100x50x20_hole.step")
    stp_path = os.path.join(repo_dir, "cad_part_100x50x20_hole.stp")
    stl_path = os.path.join(repo_dir, "cad_part_100x50x20_hole.stl")
    
    export_step(part, step_path)
    export_step(part, stp_path)
    export_stl(part, stl_path)
    print("Exported: .step, .stp, .stl successfully to repo directory!")

if __name__ == "__main__":
    build()
