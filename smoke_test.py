import torch
from __init__ import ShotViewReference
s = ShotViewReference()
front, side = torch.zeros(1,8,9,3), torch.ones(1,4,6,3)
assert s.select("profile_left",front,profile_left=side)[0] is side
assert "fallback" in s.select("profile_right",front,True)[1]
try: s.select("profile_right",front)
except ValueError: pass
else: raise AssertionError("missing view accepted")
