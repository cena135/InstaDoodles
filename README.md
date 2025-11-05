# 🎨 InstaDoodles
it can turn any image into live doodle art drawn by your mouse!

---

## 🪄 What It Does
InstaDoodles automatically draws an image on your screen (like in MS Paint) using Python and computer vision.  
It turns pictures into contour art.

---

## ⚙️ Tech Stack
- **Python**
- **OpenCV** – for edge detection  
- **PyAutoGUI** – to simulate drawing  
- **NumPy** – for image handling

---

## 🚀 Setup

### 1️⃣ Clone the repo
```bash
git clone https://github.com/manitdangal/InstaDoodles.git
cd InstaDoodles
 
---

### 2️⃣ Create & activate a virtual environment (recommended)
Windows PowerShell:
```powershell
py -3 -m venv .venv
. .\.venv\Scripts\Activate.ps1
```

### 3️⃣ Install dependencies
```powershell
pip install -r requirements.txt
```

### 4️⃣ Run (preview or real)
- Dry-run (prints actions, no mouse movement):
```powershell
python doddles.py --dry-run
```
- Real run (will control your mouse):
```powershell
python doddles.py
```

You have a 5-second delay before drawing starts. Press Esc or Q at any time to stop.

---

## ⚠️ Safety & Tips
- This script simulates mouse input and will click or drag across your screen. Close or move any unsaved documents or sensitive windows before running.
- The script supports two key-stop mechanisms:
	- Global (recommended): requires the `keyboard` package — press Esc or Q even when another window is focused.
	- Console fallback: if `keyboard` isn't available the console must be focused to detect Q/Esc.
- PyAutoGUI has a failsafe: move the mouse to the top-left corner to abort (if PyAutoGUI path is used).
- To reduce flicker or speed up drawing further, adjust the `scale` and simplification parameters in `doddles.py`.

## 🛠️ Options you can add or tune
- `--dry-run`: print moves instead of performing them (safe test).
- `--max-points N`: limit points per contour to trade quality for speed.
- `--center` (default): draw centered on the primary display. You can modify `start_x/start_y` in the script for a custom offset.

## Troubleshooting
- If global key detection doesn't respond on Windows, try running PowerShell as Administrator before installing `keyboard`.
- If `pyautogui` actions are slow, ensure `pyautogui.PAUSE` is set to `0` in the script and check your system for input-rate limitations.

---

## License
MIT
