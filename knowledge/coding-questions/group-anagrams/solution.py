def group_anagrams(strings):
  groups = {}
  for string in strings:
    key = ''.join(sorted(string))
    groups.setdefault(key, []).append(string)
  return list(groups.values())
