import cv2
import numpy as np

# If cv2 is available, or use PIL
for name in ['corredor_1.jpeg', 'corredor_2.jpeg', 'corredor_3.jpeg']:
    try:
        import cv2
        img = cv2.imread('Fotos/' + name)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 50, 150)
        # Find vertical lines
        lines = cv2.HoughLinesP(edges, 1, np.pi/180, threshold=100, minLineLength=100, maxLineGap=10)
        v_lines = []
        if lines is not None:
            for l in lines:
                x1, y1, x2, y2 = l[0]
                if abs(x1 - x2) < 10 and abs(y1 - y2) > 100:
                    v_lines.append(x1)
        print(f"{name}: {len(v_lines)} vertical lines")
    except Exception as e:
        print(f"Error {name}: {e}")
