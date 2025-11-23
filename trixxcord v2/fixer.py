import os

# The folder where your commands are
folder = "cogs"

print("[-] Starting Auto-Fixer for Discord.py 2.0...")

if not os.path.exists(folder):
    print("Error: 'cogs' folder not found!")
    exit()

for filename in os.listdir(folder):
    if filename.endswith(".py"):
        filepath = os.path.join(folder, filename)
        
        with open(filepath, "r") as f:
            content = f.read()
            
        original_content = content
        
        # Fix 1: Change "def setup(bot):" to "async def setup(bot):"
        if "def setup(bot):" in content and "async def setup(bot):" not in content:
            content = content.replace("def setup(bot):", "async def setup(bot):")
            
        # Fix 2: Change "bot.add_cog(" to "await bot.add_cog("
        if "bot.add_cog(" in content and "await bot.add_cog(" not in content:
            content = content.replace("bot.add_cog(", "await bot.add_cog(")
            
        # Only write to file if changes were made
        if content != original_content:
            with open(filepath, "w") as f:
                f.write(content)
            print(f"[+] Fixed: {filename}")
        else:
            print(f"[=] Already correct: {filename}")

print("\n[!] All done! You can now run main.py")

