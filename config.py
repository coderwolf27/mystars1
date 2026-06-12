import os

BOT_TOKEN = os.getenv("BOT_TOKEN", "8026905447:AAHM-7JS3jdnKJrm0lUUlAVM_VqTdnQoSzo")

# Multiple admins support
ADMIN_IDS: list[int] = [
    int(x.strip()) 
    for x in os.getenv("ADMIN_IDS", "1899208318").split(",")
    if x.strip().isdigit()
]

print(f"Loaded {len(ADMIN_IDS)} admin(s): {ADMIN_IDS}")
