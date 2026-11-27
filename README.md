# 🛠️ CAD Parametric Models for SolidWorks & Autodesk Fusion 360

標準 3D CAD 參數化幾何建模範例專案，支援 **Dassault SolidWorks** 與 **Autodesk (Fusion 360 / Inventor)** 雙平台跨系統無損實體匯入與自動化腳本驅動。

![CAD Modeling Steps Preview](cad_modeling_steps_preview.png)

---

## 📐 零件幾何規格 (Specifications)

| 幾何參數 | 規格數值 | 備註說明 |
| :--- | :--- | :--- |
| **外部尺寸** | `100.00 mm (長) × 50.00 mm (寬) × 20.00 mm (高)` | 基準面中心對稱 |
| **中心穿孔** | `直徑 Ø20.00 mm (半徑 R10.00 mm)` | 完全貫穿 (Through All) |
| **拓撲面數 (B-Rep Faces)** | `7 個流形面` | 6 個外框平面 + 1 個內孔圓柱曲面 |
| **實體淨體積** | `93,716.81 mm³` | 數學解析體積（非三角形網格近似） |
| **表面積** | `17,256.64 mm²` | 含頂底面、四側面與內孔壁 |
| **材質估算 (6061 鋁合金)** | `約 0.253 kg (253 g)` | 密度 2.70 g/cm³ |

---

## 📦 專案檔案清單 (Repository Structure)

```
cad_parametric_models/
├── cad_part_100x50x20_hole.step    # 國際標準 ISO 10303-21 AP214 B-Rep 無損實體檔 (首選)
├── cad_part_100x50x20_hole.stp     # 同上，通用副檔名別名
├── cad_part_100x50x20_hole.stl     # 二進位 3D 列印三角網格檔 (適用 Bambu Studio / Cura)
├── Fusion360_AutoModel_100x50x20.py # Autodesk Fusion 360 原生 Python 參數化建模腳本 (自動產出 .f3d)
├── SolidWorks_AutoModel_100x50x20.py# SolidWorks Win32 COM 自動化建模腳本 (自動產出 .SLDPRT)
├── generate_models.py              # OpenCASCADE 幾何引擎重新生成腳本
└── cad_modeling_steps_preview.png  # 4 步驟建模與工程視圖預覽圖
```

---

## 🚀 軟體開檔與使用說明

### 1. Autodesk Fusion 360
- **直接開啟實體**：點選 `File` → `Open`（或 Data Panel `Upload`），選擇 `cad_part_100x50x20_hole.step`，秒級載入為無損 BRepBody 實體。
- **執行原生腳本（含時間軸 Timeline）**：
  1. 按下 `Shift + S` 開啟 **Scripts and Add-Ins**。
  2. 選擇 `Python` 並載入 `Fusion360_AutoModel_100x50x20.py`。
  3. 點擊 `Run`：自動繪製草圖、拉伸實體，並自動匯出 `.f3d` 封存檔至桌面。

### 2. Dassault SolidWorks
- **直接開啟實體**：將 `cad_part_100x50x20_hole.step` 直接拖入 SolidWorks，自動識別為標準 Solid Body 實體，可直接標註尺寸或進行特徵切削。
- **執行自動化腳本**：
  在 Windows 終端機執行 `python SolidWorks_AutoModel_100x50x20.py`，即刻自動呼叫 SolidWorks COM 引擎建立具備 FeatureManager 設計樹的原生 `.SLDPRT`。

---

## 📄 License
MIT License
