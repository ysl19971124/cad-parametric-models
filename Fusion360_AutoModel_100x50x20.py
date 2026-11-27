# Author: Antigravity Assistant
# Description: Autodesk Fusion 360 Parametric Model Generator (100x50x20mm with 20mm Through Hole)
# Compatibility: Autodesk Fusion 360 (all versions)

import adsk.core
import adsk.fusion
import traceback
import os

def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui  = app.userInterface
        
        # 1. 建立或取得當前 Design
        doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
        design = app.activeProduct
        root_comp = design.rootComponent
        
        # 2. 在 XY 基準面上建立草圖 (Sketch)
        xy_plane = root_comp.xYConstructionPlane
        sketches = root_comp.sketches
        sketch = sketches.add(xy_plane)
        sketch.name = "Base_Sketch_100x50_Hole20"
        
        # 3. 繪製 100mm x 50mm 中心矩形 (Fusion 內部單位為公分 cm)
        # 半長 5cm, 半寬 2.5cm
        lines = sketch.sketchCurves.sketchLines
        p1 = adsk.core.Point3D.create(-5.0, -2.5, 0)
        p2 = adsk.core.Point3D.create(5.0, -2.5, 0)
        p3 = adsk.core.Point3D.create(5.0, 2.5, 0)
        p4 = adsk.core.Point3D.create(-5.0, 2.5, 0)
        
        l1 = lines.addByTwoPoints(p1, p2)
        l2 = lines.addByTwoPoints(p2, p3)
        l3 = lines.addByTwoPoints(p3, p4)
        l4 = lines.addByTwoPoints(p4, p1)
        
        # 4. 在原點繪製中心貫穿孔圓形 (直徑 20mm = 半徑 1.0cm)
        circles = sketch.sketchCurves.sketchCircles
        center_circle = circles.addByCenterRadius(adsk.core.Point3D.create(0, 0, 0), 1.0)
        
        # 5. 取得封閉輪廓 (排除中心孔)
        # 尋找含有內孔邊界的 profile，或者面積等於 50-pi 的 profile
        target_profile = None
        for prof in sketch.profiles:
            if prof.profileLoops.count > 1:
                target_profile = prof
                break
        if not target_profile:
            target_profile = sketch.profiles.item(0)
            
        # 6. 特徵長料擠出 20mm (2.0 cm)
        extrudes = root_comp.features.extrudeFeatures
        ext_input = extrudes.createInput(target_profile, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
        distance = adsk.core.ValueInput.createByReal(2.0) # 2cm = 20mm
        ext_input.setDistanceExtent(False, distance)
        extrude_feature = extrudes.add(ext_input)
        extrude_feature.name = "Boss_Extrude_20mm"
        
        # 7. 自動匯出為 .f3d 本機檔案 (存放在使用者桌面)
        desktop_dir = os.path.join(os.path.expanduser("~"), "Desktop")
        export_f3d_path = os.path.join(desktop_dir, "cad_part_100x50x20_hole.f3d")
        
        try:
            export_mgr = design.exportManager
            f3d_options = export_mgr.createFusionArchiveExportOptions(export_f3d_path, root_comp)
            export_mgr.execute(f3d_options)
            ui.messageBox(
                f"✅ Autodesk Fusion 360 零件建模成功！\n\n"
                f"• 規格：100 × 50 × 20 mm（中心貫穿孔 Ø20 mm）\n"
                f"• 已自動匯出原生檔案至桌面：\n{export_f3d_path}",
                "建模完成"
            )
        except Exception as e:
            ui.messageBox(
                f"✅ Autodesk Fusion 360 建模成功！\n"
                f"（可直接點擊左上角 File -> Save 或 Export 儲存為 .f3d 檔）",
                "建模完成"
            )

    except:
        if ui:
            ui.messageBox(f"建模失敗:\n{traceback.format_exc()}", "錯誤")
