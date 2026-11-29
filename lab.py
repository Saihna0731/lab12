import sys

import matplotlib
import matplotlib.pyplot as plt
import numpy as np

# Python, numpy хувилбарыг хэвлэнэ
print("Python:", sys.version.split()[0])
print("numpy:", np.__version__)
print("matplotlib:", matplotlib.__version__)

# 12.5-ын жижиг жишээ: шүхэр авах уу? Бороо орох магадлал 0.3
take = [(0.3, 70), (0.7, 80)]
leave = [(0.3, 0), (0.7, 100)]
eu = lambda outs: sum(p * u for p, u in outs)
print(eu(take), eu(leave))
