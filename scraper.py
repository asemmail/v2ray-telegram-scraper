import asyncio
import os
from pathlib import Path
from telethon import TelegramClient
from test_parser import extract_configs

API_ID = int(os.environ.get("TG_API_ID", "0"))
API_HASH = os.environ.get("TG_API_HASH", "")

# ضع هنا معرفات القنوات العامة مثل: ["channel_username_1", "channel_username_2"]
CHANNELS: list[str] = ["qianglie", "ingxvless"]
MESSAGES_PER_CHANNEL = 100
DELAY_BETWEEN_CHANNELS_SEC = 2.0


async def scrape_channels() -> dict[str, list[str]]:
  if not API_ID or not API_HASH:
    raise ValueError(
        "يرجى ضبط متغيرات البيئة TG_API_ID و TG_API_HASH قبل التشغيل."
    )

  combined_text_parts: list[str] = []

  async with TelegramClient("v2ray_session", API_ID, API_HASH) as client:
    for channel in CHANNELS:
      try:
        async for message in client.iter_messages(
            channel, limit=MESSAGES_PER_CHANNEL
        ):
          if message.text:
            combined_text_parts.append(message.text)
      except Exception as exc:
        print(f"[تحذير] تعذر قراءة القناة '{channel}': {exc}")

      await asyncio.sleep(DELAY_BETWEEN_CHANNELS_SEC)

  full_text = "\n".join(combined_text_parts)
  return extract_configs(full_text)


def save_results(grouped: dict[str, list[str]], output_dir: str = "output"):
  out_path = Path(output_dir)
  out_path.mkdir(parents=True, exist_ok=True)

  all_unique: list[str] = []
  seen: set[str] = set()

  for proto, links in grouped.items():
    proto_file = out_path / f"{proto}.txt"
    proto_file.write_text(
        "\n".join(links) + ("\n" if links else ""), encoding="utf-8"
    )
    print(f"{proto.upper()}: {len(links)} رابط -> {proto_file}")

    for link in links:
      if link not in seen:
        seen.add(link)
        all_unique.append(link)

  all_file = out_path / "all_configs.txt"
  all_file.write_text(
      "\n".join(all_unique) + ("\n" if all_unique else ""), encoding="utf-8"
  )
  print(f"الإجمالي الفريد: {len(all_unique)} رابط -> {all_file}")


if __name__ == "__main__":
  results = asyncio.run(scrape_channels())
  save_results(results)