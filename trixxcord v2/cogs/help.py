import discord
from discord.ext import commands

class Help(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def help(self, ctx):
        # Start the message
        msg = "🔥 **TRIXXCORD COMMANDS** 🔥\n"
        
        # Loop through every folder (Cog) to find commands
        for cog_name, cog in self.bot.cogs.items():
            visible_commands = []
            
            # Get commands that aren't hidden
            for command in cog.get_commands():
                if not command.hidden:
                    visible_commands.append(command.name)
            
            # If we found commands, add them to the list
            if visible_commands:
                msg += f"\n**📂 {cog_name}**\n"
                # Use a code block to make it look cool and organized
                msg += f"```ini\n[{', '.join(visible_commands)}]\n```"

        # Send the message (split if it's too long for Discord)
        if len(msg) > 2000:
            await ctx.send(msg[:1900] + "...\n(Message too long, view console for rest)")
        else:
            await ctx.send(msg)

async def setup(bot):
    await bot.add_cog(Help(bot))

