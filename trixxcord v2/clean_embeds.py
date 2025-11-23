import os
import re

folder = "cogs"
print("[-] Converting Embeds to Text for SelfBot safety...")

if not os.path.exists(folder):
    print("Error: 'cogs' folder not found!")
    exit()

for filename in os.listdir(folder):
    if filename.endswith(".py"):
        filepath = os.path.join(folder, filename)
        
        with open(filepath, "r") as f:
            content = f.read()
        
        original_content = content
        
        # This replaces the command that tries to send an embed
        # It changes: await ctx.send(embed=embed)
        # To: await ctx.send(f"__**{embed.title}**__\n{embed.description}")
        
        # Pattern 1: Standard embed=embed
        content = content.replace("await ctx.send(embed=embed)", 
                                "try:\n            await ctx.send(f'__**{embed.title}**__\\n{embed.description}')\n        except:\n            await ctx.send('Command executed (Embed content hidden)')")

        # Pattern 2: embed=em
        content = content.replace("await ctx.send(embed=em)", 
                                "try:\n            await ctx.send(f'__**{em.title}**__\\n{em.description}')\n        except:\n            await ctx.send('Command executed (Embed content hidden)')")

        if content != original_content:
            with open(filepath, "w") as f:
                f.write(content)
            print(f"[+] Fixed Embeds in: {filename}")
        else:
            print(f"[=] No changes needed: {filename}")

print("\n[!] Embeds removed. You can run main.py now!")

