class Streamer:
    def live(self):
        return "Запускаю стрим! Подписывайтесь, ставьте лайки!"
    def earn(self):
        return "Заработал 500 донатов за 2 часа"

class TikToker:
    def live(self):
        return "Снимаю трендовый тикток под песню месяца!"

    def viral(self):
        return "Набрал 3 миллиона просмотров за сутки!"

class Mutant:
    def live(self):
        return "Я... я свечусь в темноте... это мой вайб..."

    def superpower(self):
        return "Летаю и стреляю лазерами из глаз"

class GlowStreamer(Streamer, Mutant):

     def ultimate_content(self):
         stream_part = self.live()
         power_part = self.superpower()
         return f"ULTIMATE CONTENT: {stream_part}, POWER: {power_part}"
class ViralCyborg(TikToker, Mutant):
    def ultimate_content(self):
        viral_part = self.viral()
        power_part = self.superpower()
        return f"Viral Cyborg: {viral_part}, POWER: {power_part}"

class Donate(Streamer,TikToker):
    def ultimate_content(self):
        earn_part = self.live()
        viral_part = self.viral()
        return f"DONATE: {earn_part}, VIRAL: {viral_part}"

glow = GlowStreamer()
cyborg = ViralCyborg()
mage = Donate()

for i,cls in enumerate(GlowStreamer.__mro__):
    print(f" {i+1}. {cls.__name__}")

for i,cls in enumerate(ViralCyborg.__mro__):
    print(f" {i+1}. {cls.__name__}")

for i,cls in enumerate(Donate.__mro__):
    print(f" {i+1}. {cls.__name__}")

print("GlowStreamer.live():", glow.live())
print("Сработал Streamer.live(), потому что в MRO Streamer идет первым")
print("-------")

print("ViralCyborg.live():", cyborg.live())
print("Сработал TikToker.live(), потому что в MRO TikToker идет первым")
print("-------")

print("DonateMage.live():", mage.live())
print("Сработал Streamer.live(), потому что в MRO Streamer идет первым")
print("-------")

print("GlowStreamer.ultimate_content():", glow.ultimate_content())
print("-------")
print("ViralCyborg.ultimate_content():", cyborg.ultimate_content())
print("-------")
print("Donate.ultimate_content():", mage.ultimate_content())

