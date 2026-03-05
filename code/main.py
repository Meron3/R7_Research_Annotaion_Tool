# main.py
from app_ui import AnnotationApp

# --- 設定 ---
# 自動アノテーションに使うYOLOv8モデルのパス
# 使わない場合は 'yolov8n.pt' のままでOK
# YOUR_MODEL_PATH = "yolov8n.pt" 
YOUR_MODEL_PATH = "best.pt" 

if __name__ == "__main__":
    app = AnnotationApp(model_path=YOUR_MODEL_PATH)
    app.mainloop()