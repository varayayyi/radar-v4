import json, os

for fn in os.listdir("/input"):
  gs = json.load(open("/input/" + fn))["games"]
  es = [sum(g["daily_visits"][-4:]) > sum(g["daily_visits"][:4]) for g in gs if g["days_since_release"] > 59]
  r = sum(es) / (len(es) or 1)
  cs = []
  for g in gs:
    v = g["visits"]
    a = g["days_since_release"]
    if 0 < v < 25000 and 9 < a < 60:
      y = [(u + 1) ** .1 for u in g["daily_visits"][-a:]]
      n = len(y)
      m = sum(y) / n
      t = (n - 1) / 2
      b = sum((u - t) * y[u] for u in range(n)) / sum((u - t) ** 2 for u in range(n))
      f = g["favorites"] * g["avg_session_min"]
      q = m + b * t + .4 * r + 35 * max(0, b) * f / (f + v / 2) - 50 * sum((y[u] - m - b * (u - t)) ** 2 for u in range(n)) / n
      if q > 2.45:
        cs += [(-q, g["id"])]
  json.dump([c[1] for c in sorted(cs)[:10]], open("/output/" + fn[:-3] + ".out", "w"))
