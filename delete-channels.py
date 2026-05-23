import discord,os

class MyClient( discord.Client):
    async def on_ready(self):
        print(f"Logged on as {self.user} !")
        t =  self.get_guild(os.environ["GUILD_ID"])
        for i in t.text_channels:
            if "closed-" in i.name: #change the condition conveniently 
                 print(i.name)
                 #to delete use await i.delete() for more methods checkout https://discordpy.readthedocs.io/en/stable/api.html?highlight=channels#discord.TextChannel

intents= discord.Intents.default()
intents.message_content = True

client = MyClient(intents=intents)
client.run(os.environ["APP_TOKEN"])

