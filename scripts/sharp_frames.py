"""Lọc khung hình nét nhất của từng trang giấy trong video quay lật đề.

Dùng: python -I -X utf8 sharp_frames.py video.mp4 OUT_DIR [fps]
Lấy mẫu `fps` khung/giây, chấm độ nét (phương sai Laplacian), giữ các khung nét,
gộp khung gần giống nhau (dHash) và chỉ giữ khung nét nhất mỗi nhóm.
"""
import sys, os
import cv2
import numpy as np

video, out = sys.argv[1], sys.argv[2]
fps_s = float(sys.argv[3]) if len(sys.argv) > 3 else 6
os.makedirs(out, exist_ok=True)
cap = cv2.VideoCapture(video)
step = max(1, round(cap.get(cv2.CAP_PROP_FPS) / fps_s))


def dhash(g):
    s = cv2.resize(g, (17, 16))
    return (s[:, 1:] > s[:, :-1]).flatten()


frames, i = [], 0
while True:
    ok, f = cap.read()
    if not ok:
        break
    if i % step == 0:
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        sharp = cv2.Laplacian(cv2.resize(g, (360, 640)), cv2.CV_64F).var()
        frames.append((i, sharp, dhash(g), f))
    i += 1

thr = np.percentile([s for _, s, _, _ in frames], 60)
# Mỗi lần dừng tay trên một trang = một chuỗi khung nét liền nhau → giữ khung nét nhất của chuỗi.
keep, run = [], []
for fr in frames + [(10**9, 0, None, None)]:
    if fr[1] >= thr and (not run or fr[0] - run[-1][0] <= 2 * step):
        run.append(fr)
        continue
    if run:
        keep.append(max(run, key=lambda x: x[1]))
    run = [fr] if fr[1] >= thr else []

for idx, sharp, _, f in sorted(keep, key=lambda x: x[0]):
    cv2.imwrite(os.path.join(out, f"f{idx:05d}.jpg"), f, [cv2.IMWRITE_JPEG_QUALITY, 92])
print(len(frames), "mẫu →", len(keep), "khung giữ lại")
