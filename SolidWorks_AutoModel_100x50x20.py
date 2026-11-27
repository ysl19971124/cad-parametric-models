import win32com.client
import pythoncom

def build_solidworks_part():
    """
    SolidWorks 2016-2026 自動化參數建模腳本
    規格：100 x 50 x 20 mm 矩形工件，中心 Ø20 mm 貫穿孔
    """
    print("正在連線至 SolidWorks...")
    swApp = win32com.client.Dispatch("SldWorks.Application")
    swApp.Visible = True

    # 建立新零件 (swDocPART = 1)
    template = swApp.GetUserPreferenceStringValue(7)
    swModel = swApp.NewDocument(template, 0, 0, 0)
    if not swModel:
        swModel = swApp.NewPart()

    swModelDocExt = swModel.Extension

    # 1. 選擇前基準面開啟草圖
    swModelDocExt.SelectByID2("前基準面", "PLANE", 0, 0, 0, False, 0, pythoncom.Nothing, 0)
    swModel.SketchManager.InsertSketch(True)

    # 2. 繪製中心矩形 100mm x 50mm (單位: 公尺 m -> 0.1m x 0.05m)
    swModel.SketchManager.CreateCenterRectangle(0, 0, 0, 0.05, 0.025, 0)

    # 3. 繪製中心孔 (直徑 20mm -> 半徑 0.01m)
    swModel.SketchManager.CreateCircleByRadius(0, 0, 0, 0.01)

    # 4. 特徵長料擠出 20mm (0.02m)
    swModel.FeatureManager.FeatureExtrusion2(
        True, False, False, 0, 0,
        0.02, 0.02, False, False, False, False,
        0, 0, False, False, False, False,
        True, True, True, 0, 0, False
    )

    swModel.ClearSelection2(True)
    swModel.ViewZoomtofit2()
    print("✅ SolidWorks 零件自動建模完成！")

if __name__ == "__main__":
    build_solidworks_part()
