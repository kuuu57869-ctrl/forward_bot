from telethon import TelegramClient, events
import base64

# === Telegram API ===
api_id = 35920123
api_hash = "e7932dd886411ca105c2e533eb240fc1"

# === client ကို အရင်ဖန်တီးရမယ် ===
client = TelegramClient("session_name", api_id, api_hash)

# === /decrypt handler ===
@client.on(events.NewMessage(pattern=r'^/decrypt\s+(.+)'))
async def decrypt_handler(event):
    try:
        encoded = event.pattern_match.group(1).strip()

        # padding fix
        encoded += "=" * (-len(encoded) % 4)

        decoded = base64.b64decode(encoded).decode("utf-8", errors="replace")

        await event.reply(
            f"✅ Decoded text:\n<code>{decoded}</code>",
            parse_mode="html"
        )

    except Exception:
        await event.reply("❌ Decode error")

# === bot start ===
client.start()
client.run_until_disconnected()