def get_or(a: list, idx: int, default = None):
  try:
    return a[idx]
  except:
    return default
