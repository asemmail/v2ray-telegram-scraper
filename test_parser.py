import re


def extract_configs(text: str) -> dict[str, list[str]]:
  patterns = {
      "vless": r"(?:^|[\s\"'<>])(vless://[^\s\"'<>]+)",
      "vmess": r"(?:^|[\s\"'<>])(vmess://[^\s\"'<>]+)",
      "trojan": r"(?:^|[\s\"'<>])(trojan://[^\s\"'<>]+)",
      "ss": r"(?:^|[\s\"'<>])(ss://[^\s\"'<>]+)",
  }

  results: dict[str, list[str]] = {}
  seen: set[str] = set()

  for proto, pattern in patterns.items():
    matches = re.findall(pattern, text, flags=re.IGNORECASE | re.MULTILINE)
    unique_links: list[str] = []
    for link in matches:
      cleaned = link.strip()
      if cleaned not in seen:
        seen.add(cleaned)
        unique_links.append(cleaned)
    results[proto] = unique_links

  return results


if __name__ == "__main__":
  sample_text = """
سيرفر جديد:
vless://11111111-1111-1111-1111-111111111111@example.com:443?encryption=none&security=tls#TestVLESS
vmess://eyJhZGQiOiIxMjcuMC4wLjEiLCJwb3J0IjoiNDQzIn0=
trojan://password123@trojan.example.com:443#TestTrojan
ss://YWVzLTI1Ni1nY206cGFzc3dvcmQ=@ss.example.com:8388#TestSS
تكرار نفس الرابط:
vless://11111111-1111-1111-1111-111111111111@example.com:443?encryption=none&security=tls#TestVLESS
"""

  grouped = extract_configs(sample_text)
  for proto, links in grouped.items():
    print(f"=== {proto.upper()} ({len(links)}) ===")
    for link in links:
      print(link)