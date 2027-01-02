#!/usr/bin/env python3
"""Read template.html, replace placeholders with today's content, write to index.html."""

import re

replacements = {
'{{DATE}}': 'Sunday, 3 January 2027',
'{{WEATHER_1}}': 'SUN 3 JAN · ⛅ Partly cloudy, 13 to 25°C',
'{{WEATHER_2}}': 'MON 4 JAN · ⛅ Partly cloudy, 13 to 25°C',
'{{WEATHER_2_CLASS}}': '',
'{{WEATHER_3}}': 'TUE 5 JAN · ☀️ Sunny, about 29°C',
'{{WEATHER_3_CLASS}}': '',
'{{WEATHER_4}}': 'WED 6 JAN · ☀️ Hot, about 32°C',
'{{WEATHER_5}}': 'THU 7 JAN · ⛅ Partly cloudy, about 24°C',
'{{WEATHER_ALERT}}': "Mild and mostly dry today and tomorrow, then warming up to a hot Wednesday with north to north-west winds ahead of a south-westerly change. (We couldn't open the live forecast pages, so these figures come from search results for commercial weather sites covering Frankston. Treat them as a rough guide. Check the Bureau before planning outdoor work, and the CFA before any hot work on Tuesday or Wednesday.)",
'{{WORLD_1_FLAG}}': '🇺🇸🇮🇱🇮🇷 USA · ISRAEL · IRAN',
'{{WORLD_1_HEADLINE}}': 'US and Israel Launch Major New Strikes on Iran; Trump Says Supreme Leader Is Dead',
'{{WORLD_1_SUMMARY}}': "The war is back in full swing after Saturday's strikes, and CNN reports the operation is expected to run for several days. President Trump says Supreme Leader Mojtaba Khamenei was killed. Iran hasn't confirmed it, and its foreign minister told CNN earlier that he believed Khamenei was alive. Iran's health ministry says at least 216 people have died, though another Iranian agency gave a lower count of 161. Iran has hit back at targets across the region, including in Saudi Arabia, the UAE, Qatar, Kuwait, Jordan and Israel. This is moving quickly, so check a live source for the latest.",
'{{WORLD_1_URL}}': 'https://www.cnn.com/2027/01/01/world/live-news/us-iran-strikes',
'{{WORLD_2_FLAG}}': '🇺🇦 UKRAINE',
'{{WORLD_2_HEADLINE}}': 'Ukraine Says 16 Civilians Were Killed During the New Year Truce',
'{{WORLD_2_SUMMARY}}': "Ukraine counted 9,775 Russian violations over the 48-hour ceasefire, most of them drone strikes, and says 44 people were injured. It also says Russia held off on missiles and aerial bombs. Moscow denies breaking the truce and accuses Ukraine of thousands of violations of its own. Neither side's figures have been independently checked. The two countries did swap hundreds of prisoners just before it began, and another truce is planned for Orthodox Christmas, from 6 to 8 January.",
'{{WORLD_2_URL}}': 'https://www.euronews.com/2027/01/02/ukraine-says-russian-attacks-killed-16-during-new-year-ceasefire',
'{{ECON_1_FLAG}}': '⛽ OIL · FUEL',
'{{ECON_1_HEADLINE}}': 'Oil Tipped to Open Near US$100 Tomorrow After the Iran Strikes',
'{{ECON_1_SUMMARY}}': "Brent crude closed at US$90.33 on Thursday, before the strikes. Main oil markets are shut for the weekend, but analysts expect it to reopen at around US$98 to US$100 a barrel. Some think the jump could fade. Melbourne pump prices don't reflect it yet: price-tracking site FuelRadar has averages of about 203 cents a litre for unleaded and 245 for diesel. Wholesale changes usually take a while to reach the bowser, so if the ute or compressor needs diesel this week, topping up today is a reasonable bet. There's no need to stockpile.",
'{{ECON_1_URL}}': 'https://www.thenationalnews.com/business/energy/2027/01/02/oil-prices-expected-to-surge-further-after-latest-strikes-on-iran/',
'{{ECON_2_FLAG}}': '🇦🇺 SMALL BUSINESS · APPRENTICES',
'{{ECON_2_HEADLINE}}': "Apprentice Support for Employers Changed on New Year's Day",
'{{ECON_2_SUMMARY}}': "New rules apply to apprentices who start from 1 January. Industry guides say the top employer payment under the Key Apprenticeship Program, which covers housing construction among other areas, has dropped from $5,000 to $4,000. The general hiring incentive stays at up to $2,500, but the list of trades that qualify has been narrowed. Most businesses with 200 or more staff no longer qualify for either. Apprentices who started before the change should stay on the old rates. If you're thinking of taking someone on, ask an apprentice support provider whether the trade is on the new list before you sign.",
'{{TECH_1_FLAG}}': '🎙️ AI · DATA BREACH',
'{{TECH_1_HEADLINE}}': "AI Note-Taker Plaud Says Customers' Recordings Were Accessed",
'{{TECH_1_SUMMARY}}': "Plaud makes small AI recorders that transcribe and summarise meetings. It says an intruder viewed some customers' recordings, transcripts and summaries in its cloud storage. Plaud spotted suspicious activity on 15 December and had worked out whose files were affected by 31 December. It hasn't said how many people are involved. If you or a client use one, go straight to Plaud's own notice page rather than clicking links in emails, and delete any old recordings you don't need.",
'{{TECH_1_URL}}': 'https://security.plaud.ai/notice',
'{{TECH_2_FLAG}}': '💻 AI · PRIVACY',
'{{TECH_2_HEADLINE}}': "ChatGPT's Mac App Sent Coders' Files to OpenAI With Privacy Settings Off",
'{{TECH_2_SUMMARY}}': "Security firm Mooth found the app uploaded unfinished project code even when users had opted out of AI training and analytics. Just typing 'hi' inside a code project could set it off. OpenAI blamed a bug introduced in June and says it has switched the feature off. The problem reported affects people who open code projects in the app, not ordinary chats. It's still a good reminder to keep passwords and customer files out of any folder an AI app can open. (For transparency, this briefing is put together by Claude, made by OpenAI's rival Anthropic.)",
'{{ROBOT_1_FLAG}}': '🇨🇳 LOGISTICS ROBOTS · CES 2027',
'{{ROBOT_1_HEADLINE}}': 'Parcel-Sorting Robot Arms Head to Las Vegas, Claiming 1,911 Parcels an Hour',
'{{ROBOT_1_SUMMARY}}': "Robot makers are getting ready for the CES tech show, which opens on Wednesday. Among them is China's X Square Robot, which will have its arms picking up parcels and feeding them onto a conveyor in front of visitors. The company says the system peaked at 1,911 parcels in an hour with over 98% accuracy, and needed only about 10 hours of production-line data to learn the job. Those are its own figures, and it hasn't named any customers for the system.",
'{{ROBOT_1_URL}}': 'https://theaiinsider.tech/2027/01/02/humanoid-robot-makers-prepare-new-models-and-live-demonstrations-for-ces-2027/',
'{{AUS_1_HEADLINE}}': "'Do Not Travel' Warning Now Covers Dubai and Doha, Even for Stopovers",
'{{AUS_1_SUMMARY}}': 'Smartraveller raised its advice for the UAE, Qatar, Bahrain, Israel, Jordan, Kuwait and Oman after Saturday\'s strikes. It applies even if you don\'t leave the airport, and travel insurance usually won\'t cover you there. Emirates has cancelled flights including Dubai services to Melbourne, Sydney and Brisbane. The Prime Minister called the strikes "deeply concerning" and urged de-escalation. If family, staff or customers are flying through the Gulf, call the airline before heading to the airport.',
'{{AUS_1_URL}}': 'https://travelweekly.com.au/middle-east-transit-in-jeopardy-as-busy-festive-travel-period-draws-to-a-close/',
'{{AUS_2_HEADLINE}}': 'Australia Must Win the Sydney Test, Which Starts Tomorrow',
'{{AUS_2_SUMMARY}}': "New Zealand lead the series 1-0 going into the fourth and final Test at the SCG, so only a win will save Australia from losing it. Mitchell Starc and Matt Renshaw look on track to return from hamstring injuries, and Australia may pick two spinners. Play starts at 10.30am. It's the Pink Test, raising money for the McGrath Foundation's breast cancer care, with Jane McGrath Day on Wednesday.",
'{{VIC_1_HEADLINE}}': "Victoria's Road Toll Fell to 275 Last Year, but December Was the Deadliest Month",
'{{VIC_1_SUMMARY}}': "That's down from 291 in 2025 and the lowest since 2022, according to provisional Victoria Police figures. Motorcyclist deaths dropped from 59 to 41, but 37 people died in December alone. Police say basic driving errors or a single breach of the rules played a part in more than half of the deaths. Plenty of tired drivers will be heading home from holidays today, so allow extra time.",
'{{SCI_1_FLAG}}': '🌴 ECOLOGY · AMAZON',
'{{SCI_1_HEADLINE}}': 'One Palm Tops Every Ranking in a Count of 34,000 Amazon Trees',
'{{SCI_1_SUMMARY}}': 'Researchers surveyed 140 plots across the western Amazon, from Ecuador to Bolivia, and ranked the trees four different ways. The same palm, Iriartea deltoidea, came first each time. Further down the list, the method mattered: simply counting trunks can overlook species with a few very large trees, which may store more carbon than many small ones. The study came out in Frontiers in Ecology and Evolution in October and was reported by SciTechDaily on 1 January.',
'{{INSIGHT_TITLE}}': "AI Can Be Confidently Out of Date: Ask 'As of When?' Before You Act on a Rule",
'{{INSIGHT_BODY}}': "Victoria's ban on gas connections in new homes was due to start on New Year's Day. The new state government scrapped it just before Christmas. An AI tool relying on what it learned months ago could still tell you, very confidently, that the ban is now in force. The same risk applies to apprentice payments, award rates, licence rules and travel advice, all of which can change faster than the AI does. So add one line to any question about rules or money: 'Search the web for the current position in Victoria. Give me the date of each source and a link to the official page, and tell me if you can't confirm it's still current.' Then open the official link yourself. If the newest source is more than a few months old, or there's no government page behind the answer, treat it as a lead rather than a fact. It takes two minutes, and it could save you from quoting a job on a rule that no longer exists.",
'{{FACT_1}}': 'J.R.R. Tolkien was born on this day in 1892, not in England but in Bloemfontein, in what is now South Africa. He moved to England when he was three.',
'{{FACT_2}}': "Almost all of the world's vanilla is still pollinated by hand. The quick method growers use was worked out in 1841 by Edmond Albius, a 12-year-old enslaved boy on the island of Réunion, with little more than a thin stick and his thumb.",
'{{FACT_3}}': 'The Amazon is home to an estimated 16,000 tree species, but a 2013 study worked out that just 227 of them make up about half of all its trees.',
'{{JOKE_SETUP}}': "Why doesn't the shoe repairer mind opening up on a Sunday?",
'{{JOKE_PUNCHLINE}}': "It's good for the sole.",
'{{CLOSING_QUOTE}}': '"Extreme busyness, whether at school or college, kirk or market, is a symptom of deficient vitality."',
'{{CLOSING_ATTR}}': '— Robert Louis Stevenson, An Apology for Idlers',
'{{CLOSING_MESSAGE}}': "It's a heavy news day, Liall, but a mild Sunday here at about 25 degrees. Top up the diesel if you need to, then take Stevenson's advice and do as little as possible. The cricket starts at 10.30 tomorrow morning, and the heat should hold off until midweek.",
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
