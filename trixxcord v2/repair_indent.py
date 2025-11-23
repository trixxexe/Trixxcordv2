import os
import re

folder = "cogs"
print("[-] Starting Indentation Repair...")

if not os.path.exists(folder):
    print("Error: 'cogs' folder not found!")
    exit()

# Regex to find the broken block I injected previously
# It captures the indentation of the 'try' line so we can copy it
pattern = re.compile(
    r'^(\s*)try:\n\s+await ctx\.send\(f\'__\*\*\{(embed|em)\.title\}\*\*__\\n\{(embed|em)\.description\}\'\)\n\s+except:\n\s+await ctx\.send\(\'Command executed \(Embed content hidden\)\'\)',
    re.MULTILINE
)

for filename in os.listdir(folder):
    if filename.endswith(".py"):
        filepath = os.path.join(folder, filename)
        
        with open(filepath, "r") as f:
            content = f.read()
        
        # Function to replace using the correct indentation (captured in group 1)
        def fix_block(match):
            indent = match.group(1) # The spaces before 'try'
            var_name = match.group(2) # 'embed' or 'em'
            
            # Reconstruct the block using the captured indentation + 4 spaces for the body
            return (
                f"{indent}try:\n"
                f"{indent}    await ctx.send(f'__**{{{var_name}.title}}**__\\n{{{var_name}.description}}')\n"
                f"{indent}except:\n"
                f"{indent}    await ctx.send('Command executed (Embed content hidden)')"
            )

        new_content = pattern.sub(fix_block, content)

        if new_content != content:
            with open(filepath, "w") as f:
                f.write(new_content)
            print(f"[+] Repaired indentation in: {filename}")
        else:
            pass # No changes needed

print("\n[!] Repairs complete. Try running main.py now!")

