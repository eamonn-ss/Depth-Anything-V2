# import os, torch, sys
# print("Torch:", torch.__version__)
# print("CUDA available:", torch.cuda.is_available())
# print("torch.version.cuda:", torch.version.cuda)
# print("torch.backends.cudnn.version():", torch.backends.cudnn.version())
# print("CUDA_VISIBLE_DEVICES:", os.environ.get("CUDA_VISIBLE_DEVICES"))
# if torch.cuda.is_available():
#     print("Device count:", torch.cuda.device_count())
#     print("Device 0:", torch.cuda.get_device_name(0))



# import onnxruntime as ort
# print('ORT version:', ort.__version__)
# print('Has InferenceSession:', hasattr(ort, 'InferenceSession'))
# print('Providers:', ort.get_available_providers() if hasattr(ort,'get_available_providers') else 'N/A')
"""
ORT version: 1.18.1
Has InferenceSession: True
Providers: ['TensorrtExecutionProvider', 'CUDAExecutionProvider', 'AzureExecutionProvider', 'CPUExecutionProvider']
"""

# import cv2, numpy as np, onnxruntime as ort

# sess = ort.InferenceSession(
#     "weights/sim_600_400_150_v10.onnx",
#     providers=["CUDAExecutionProvider","CPUExecutionProvider"]
# )

# inp = sess.get_inputs()[0]        # e.g. name="images"
# name = inp.name
# N,C,H,W = 1,3,640,640             # 用你的模型输入尺寸

# img = cv2.imread("/path/to/your.jpg")[:, :, ::-1]  # BGR->RGB
# img = cv2.resize(img, (W, H))
# img = img.astype(np.float32) / 255.0
# img = np.transpose(img, (2,0,1))     # HWC -> CHW
# img = np.expand_dims(img, 0).copy()  # NCHW contiguous

# # 跑一次（不做 IOBinding，最简单路径）
# out = sess.run(None, {name: img})
# print("OK, outputs:", [o.shape if hasattr(o,"shape") else type(o) for o in out])
