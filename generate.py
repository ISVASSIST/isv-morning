#!/usr/bin/env python3
"""Read template.html, replace placeholders with today's content, write to index.html."""

import re

replacements = {
'{{DATE}}': 'Friday, 25 December 2026',
'{{WEATHER_1}}': 'FRI 25 DEC · ⛅ Christmas Day: mild, partly sunny, 22 to 23°C',
'{{WEATHER_2}}': 'SAT 26 DEC · 🌦️ Boxing Day: morning showers likely, about 23°C',
'{{WEATHER_2_CLASS}}': 'rain',
'{{WEATHER_3}}': 'SUN 27 DEC · 🌦️ Possible light shower, low to mid 20s',
'{{WEATHER_3_CLASS}}': 'rain',
'{{WEATHER_4}}': 'MON 28 DEC · 🌤️ Clearing and warmer, 25 to 30°C',
'{{WEATHER_5}}': 'TUE 29 DEC · 🔥 Could turn hot, 35 to 38°C',
'{{WEATHER_ALERT}}': "A mild day for Christmas lunch, with a top of about 22 or 23°C. The UV can still burn at that temperature, so put the table in the shade. Showers are likely tomorrow morning, which could delay the start of the Boxing Day Test. The one to watch is Tuesday: several forecasts have it reaching 35 to 38°C before a cool change, although they don't all agree yet. (These figures come from published Melbourne forecasts, not a live Carrum Downs reading, and Sunday to Tuesday are the least certain. Check the BoM before you make plans.)",
'{{WORLD_1_FLAG}}': '🇺🇦 🇷🇺 UKRAINE · RUSSIA',
'{{WORLD_1_HEADLINE}}': 'Christmas Truce Is Shaky but Mostly Holding, With No Long-Range Strikes Reported',
'{{WORLD_1_SUMMARY}}': "Russia and Ukraine spent the first day of their 48-hour Christmas truce accusing each other of breaking it. Russia claimed 346 Ukrainian violations, and Ukraine's military counted more than 100 by Russia, mostly artillery fire along the front line. President Zelenskyy said people had been killed and injured. But neither side reported a long-range missile or drone attack after the truce began, a big change from the barrage just hours earlier. The US is running a monitoring mission. The truce is due to end at about 8am tomorrow, Melbourne time, with two more pauses planned for New Year and Orthodox Christmas.",
'{{WORLD_1_URL}}': 'https://www.npr.org/2026/12/24/nx-s1-6091208/russia-and-ukraine-accuse-each-other-of-violating-christmas-ceasefire',
'{{WORLD_2_FLAG}}': '🕊️ BETHLEHEM · WEST BANK',
'{{WORLD_2_HEADLINE}}': 'Thousands Gather in Bethlehem for Christmas Eve, With Cautious Hope',
'{{WORLD_2_SUMMARY}}': "Thousands of people gathered in Bethlehem's Manger Square on Christmas Eve, the Associated Press reported, with scout bands playing drums and bagpipes. Cardinal Pierbattista Pizzaballa, the Latin Patriarch of Jerusalem, led the traditional procession from Jerusalem and was due to celebrate midnight mass. The town is still struggling after years of war and lost tourism. Al Jazeera counted only a few hundred people in the square by early afternoon, and said checkpoints and a deep economic crisis had kept many away.",
'{{WORLD_2_URL}}': 'https://www.usnews.com/news/world/articles/2026-12-24/thousands-gather-for-christmas-in-bethlehem-with-cautious-hope',
'{{ECON_1_FLAG}}': '📈 MARKETS',
'{{ECON_1_HEADLINE}}': 'Share Market Ends Christmas Eve Above 9,000 Points, but a February Rate Cut Looks Unlikely',
'{{ECON_1_SUMMARY}}': "The ASX 200 rose about 0.7% to 9,027 points in yesterday's shortened session, its sixth gain in a row. Miners led the way, with Fortescue up about 6.5%. The Australian dollar was around 65.1 US cents. The market is now closed until Tuesday. For small business the bigger number is the Reserve Bank's cash rate, which is still 4.85%. Futures pricing on Wednesday showed only about a 9% chance of a cut at the next decision on 9 February. If you have an equipment loan or overdraft, plan the first quarter of 2027 around today's repayments.",
'{{ECON_1_URL}}': 'https://www.abc.net.au/news/2026-12-24/asx-markets-business-news-live-updates-thursday-24-december/107534058',
'{{ECON_2_FLAG}}': '⛽ FUEL',
'{{ECON_2_HEADLINE}}': 'Oil Drops 3.5% to US$90.65 as Iran Fears Ease, a Small Win for Diesel Users',
'{{ECON_2_SUMMARY}}': "Brent crude settled at US$90.65 a barrel on Wednesday, down 3.5%, after Donald Trump said he had no immediate plan to strike Iran. It was trading at roughly US$90 to US$91.50 yesterday, in thin holiday markets. Tankers are still being attacked in the Gulf, so the relief may not last. One price tracker had Melbourne unleaded averaging 196.5 cents a litre yesterday, and its latest diesel average, from Monday, was about 243 cents. Pump prices usually trail oil by a week or two, so don't expect a big drop over the break. Compare servos before a long drive, because the gap between them is often bigger than any change in the oil price.",
'{{TECH_1_FLAG}}': '🛡️ CYBER SECURITY',
'{{TECH_1_HEADLINE}}': 'Cloudflare Says Emergency Calls to Its Hacking Response Team Are Up 3,000% This Month',
'{{TECH_1_SUMMARY}}': "Internet security company Cloudflare says calls to its cyber attack response team have jumped about 3,000% since 1 December, and it blames attackers using AI tools that work largely on their own. Treat the number with care: Cloudflare sells security services, it hasn't said how many calls it received, and the team was only handling one or two attacks a day before the jump. The basic advice still applies while the workshop is shut. Turn on two-step login for email and banking, install updates, and don't approve a login request you didn't start.",
'{{TECH_1_URL}}': 'https://techcrunch.com/2026/12/23/cloudflare-reports-3000-jump-in-cyberattack-response-calls-in-december-as-ai-hacking-takes-off/',
'{{TECH_2_FLAG}}': '🔧 AI AT WORK',
'{{TECH_2_HEADLINE}}': 'AI Bug Hunter Has Helped Fix More Than 21,000 Problems in Free, Shared Software',
'{{TECH_2_SUMMARY}}': "Anthropic says volunteer and professional maintainers have fixed 21,337 issues found by its free AI scanner, which checks open-source software, the shared code inside many everyday apps and websites. That's about a quarter of the 85,077 reports sent by 15 December. Of those rated high or critical, about 36% have been fixed. Finding problems is now the quick part, while fixing them still needs people. It's a good reason to keep installing updates on your phone, computer and office software. (This briefing is put together with Anthropic's Claude, and the figures are the company's own, so weigh that accordingly.)",
'{{ROBOT_1_FLAG}}': '🏭 FACTORY ROBOTS',
'{{ROBOT_1_HEADLINE}}': 'Unitree Puts Its Two-Armed Robot to Work Loading Parts in a Chinese Car-Seat Factory',
'{{ROBOT_1_SUMMARY}}': "Chinese robot maker Unitree, best known for robots that dance and do backflips, said on Wednesday it has put its G1-D humanoid to work at a supplier of car seats, headrests and armrests. The robot loads and unloads parts. Ordinary code handles the order of steps, checks and retries, while an AI model handles gripping and lining things up. Unitree says that makes it easier to move the robot between workstations. It didn't say how many robots are in use or whether they save any time or money, and it admits humanoids still need to become more efficient and reliable. The idea of fixed code for the steps and AI for the fiddly bits is one to watch for smaller workshops.",
'{{ROBOT_1_URL}}': 'https://www.scmp.com/tech/tech-trends/article/3379254/unitree-deploys-humanoid-robots-car-parts-factory-amid-pivot-industrial-applications',
'{{AUS_1_HEADLINE}}': 'New Budget Airline Vietjet Australia Lands Its First Jet in Brisbane',
'{{AUS_1_SUMMARY}}': "The first Boeing 737 for Vietjet Australia touched down in Brisbane yesterday. The airline hopes to start domestic flights in 2027, with one report pointing to the middle of the year. It can't carry paying passengers until the Civil Aviation Safety Authority approves it. Melbourne-based Cherrie Aviation runs the business under licence, and Vietnam's VietJet doesn't own a stake. Qantas and Virgin control about 98.5% of domestic flights, so a third player could help on fares, but new airlines have a habit of starting late.",
'{{AUS_1_URL}}': 'https://www.abc.net.au/news/2026-12-24/vietjet-plans-to-launch-australian-airline/107532178',
'{{AUS_2_HEADLINE}}': 'Sydney Faces a Cold, Wet and Windy Christmas Day as a Low Forms Off the Coast',
'{{AUS_2_SUMMARY}}': "A low-pressure system is forecast to bring heavy rain, strong winds and dangerous surf to the NSW coast today. News24 reports 50 to 100 mm is possible in Sydney, and a severe weather warning for damaging winds covers the coast from Gosford to Ulladulla. If Sydney stays below 20.7°C, the ABC says it will be the city's coldest Christmas Day in almost two decades. Perth is heading for about 34°C. If you have family driving in NSW today, tell them to check the warnings first.",
'{{VIC_1_HEADLINE}}': 'Dereel Fire Toll Rises to 12 Homes as Residents Ask Why Alerts Came Late',
'{{VIC_1_SUMMARY}}': "Early assessments now show 12 homes destroyed and three damaged by Tuesday's fires south of Ballarat, up from the three reported lost a day earlier. The count may still change. Residents told a community meeting that mobile coverage has been poor for years, and one woman said her phone alert arrived five hours after VicEmergency told people to leave. Almost 2,000 homes lost power. Telstra says its network performed as expected, with outages and extreme heat the main causes of interruptions. Police interviewed two men and released them without charge, and the investigation continues. If you're near bushland, don't rely on your phone alone: keep a battery radio handy.",
'{{SCI_1_FLAG}}': '🌌 SPACE',
'{{SCI_1_HEADLINE}}': 'Could Dark Matter Explain Strange Antimatter Hints Seen From the Space Station?',
'{{SCI_1_SUMMARY}}': "A detector on the International Space Station called AMS-02 has picked up tentative signs of antihelium, the antimatter version of the gas in party balloons. Normal space collisions should make almost none of it. A new study in Physical Review Letters suggests dark matter could be the source. In the team's model, dark matter particles destroy each other and leave behind particles that turn into antimatter nuclei, making 10 to 100 times more than a standard model does. It's an idea, not a discovery: the AMS-02 signals aren't confirmed, and the study doesn't settle whether this explains them. Phys.org covered it yesterday.",
'{{INSIGHT_TITLE}}': "Boxing Day Sales Start Tomorrow: Have AI Turn This Year's Hire and Repair Bills Into a Tool-Buying Shortlist",
'{{INSIGHT_BODY}}': "A discount only saves you money if you needed the thing. Before you look at tomorrow's sales, spend ten minutes finding out what your year says you need. Pull out this year's hire invoices and repair bills, remove any bank and account details, and give them to an AI tool. Ask: 'List every tool or machine I hired or repaired this year, how many times, and the total I spent on each. Then show which ones might be cheaper to buy or replace, and what you'd need to know to be sure.' If you hired the same item six times, it may belong on the list. If you used it once, keep hiring. Check the totals against the actual invoices, because AI can misread a scan. Then write a maximum price beside each item before you open a single sale page. Leave the big purchases until you've spoken to your accountant, and if it's not on the list, walk past it.",
'{{FACT_1}}': "Boxing Day has a trades connection. The name is usually traced to the 'Christmas box', a gift of money or goods that British households gave to servants, tradespeople and delivery workers around 26 December to thank them for the year's work.",
'{{FACT_2}}': "Christmas Island, the Australian territory in the Indian Ocean, got its name because English captain William Mynors sailed past it on Christmas Day 1643. He didn't manage to land, and the first recorded landing came 45 years later, in 1688.",
'{{FACT_3}}': "'Jingle Bells' was published in 1857 as 'One Horse Open Sleigh', and its lyrics never mention Christmas. In December 1965 it became one of the first songs played in space, when the Gemini 6 astronauts performed it on a smuggled harmonica and a set of small bells.",
'{{JOKE_SETUP}}': 'Why does the upholsterer feel right at home after Christmas lunch?',
'{{JOKE_PUNCHLINE}}': "Everyone on the couch is overstuffed, and nobody's getting up without a professional.",
'{{CLOSING_QUOTE}}': '"The season for kindling, not merely the fire of hospitality in the hall, but the genial flame of charity in the heart."',
'{{CLOSING_ATTR}}': '— Washington Irving, on Christmas, Old Christmas',
'{{CLOSING_MESSAGE}}': "Merry Christmas, Liall. It's a mild Friday in Melbourne, the tools are down, and there's nothing in this briefing that can't wait until after lunch. Spare a thought for the 12 Dereel families who lost their homes this week, and for the volunteers who stood beside them. Then put the phone away, go back for seconds, and enjoy the people around the table.",
}

with open("template.html", "r", encoding="utf-8") as f:
    html = f.read()

for placeholder, value in replacements.items():
    html = html.replace(placeholder, value)

remaining = re.findall(r"\{\{[A-Z_0-9]+\}\}", html)
if remaining:
    print(f"WARNING: Unreplaced placeholders: {remaining}")
else:
    print("All placeholders replaced successfully.")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("index.html written successfully.")
