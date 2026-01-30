import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')

# ---- KOMUTLAR ----

@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum!')

@bot.command()
async def heh(ctx, count_heh=5):
    await ctx.send("he" * count_heh)

@bot.command()
async def nabıyon(ctx):
    await ctx.send(f'İyiyim {ctx.author.mention}  Sen nasılsın?')

@bot.command()
async def abc(ctx, count_abc=10):
    await ctx.send("abc" * count_abc)

@bot.command()
async def yardim(ctx):
    mesaj = (
        " **SOHBET BOTU KOMUTLARI**\n\n"
        " `$hello` → Bot kendini tanıtır\n"
        " `$heh sayı` → he he yazar\n"
        " `$nabıyon` → Bot halini sorar\n"
        " `$abc sayı` → abc yazar\n"
        " `$yardim` → Komut listesini gösterir\n\n"
        " Ayrıca normal mesajlara da cevap veririm!"
    )
    await ctx.send(mesaj)


@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    msg = message.content.lower()

    if "merhaba" in msg:
        await message.channel.send("Merhaba 👋")
    elif "selam" in msg:
        await message.channel.send("Selam 😎")
    elif "nasılsın"
