#!/usr/bin/env python3
"""Read template.html, replace placeholders with today's content, write to index.html."""

import re

replacements = {
'{{DATE}}': 'Wednesday, 02 December 2026',
'{{WEATHER_1}}': 'WED 2 DEC · 🔥 Hot, sunny and windy, about 16-30°C',
'{{WEATHER_2}}': 'THU 3 DEC · 🥵 Hotter again, about 17-33°C, extreme UV, small storm risk late',
'{{WEATHER_2_CLASS}}': '',
'{{WEATHER_3}}': 'FRI 4 DEC · ⛅ Cooler change, about 14-26°C, slight chance of a shower',
'{{WEATHER_3_CLASS}}': '',
'{{WEATHER_4}}': 'SAT 5 DEC · 🌤️ Milder, early outlook only',
'{{WEATHER_5}}': 'SUN 6 DEC · 🌤️ Milder, early outlook only',
'{{WEATHER_ALERT}}': "Two hot days in a row. Today is sunny with a gusty northerly and a top around 30°C, and Thursday is hotter at about 33°C, with the UV index forecast to reach 12, which is extreme. The BoM has a slight chance of a thunderstorm in Melbourne's north-west suburbs on Thursday evening, though the south-east is likely to stay dry. A cooler change brings Friday back to the mid-20s. For outdoor coating work, get going early both days, watch steel surface temperatures, pot life and recoat windows, keep the wind in mind for overspray today, and make sure the crew has water, shade and sunscreen. Forecasts for the weekend are too uncertain to quote yet, so check the BoM before you plan around them.",
'{{WORLD_1_FLAG}}': '🇰🇵 NORTH KOREA · CHINA',
'{{WORLD_1_HEADLINE}}': "Kim Jong Un Gets Full State Welcome in Beijing for the First Time",
'{{WORLD_1_SUMMARY}}': "North Korean leader Kim Jong Un arrived in Beijing on Tuesday for his first official state visit to China, and held about two hours of talks with Chinese President Xi Jinping at the Great Hall of the People, CNBC, Reuters and the ABC reported. Kim has visited China several times since 2018, but China has never given his earlier trips the title of a state visit, its highest level of diplomatic protocol. Reuters says it's the first state visit by a North Korean leader since his grandfather Kim Il Sung went in 1982. Xi made his own state visit to Pyongyang in June. Analysts say the closer ties could open the door to renewed talks between the US and North Korea, but no outcomes from the meeting had been announced at the time of reporting.",
'{{WORLD_1_URL}}': 'https://www.cnbc.com/2026/12/01/north-korea-kim-jong-un-china-xi-meeting.html',
'{{WORLD_2_FLAG}}': '🇪🇪 ESTONIA · RUSSIA',
'{{WORLD_2_HEADLINE}}': "Estonia Shuts Its Russian Border for at Least Six Months After Drone Factory Arson Plot",
'{{WORLD_2_SUMMARY}}': "Estonia has closed its road border crossings with Russia for at least six months, Al Jazeera, France 24 and UPI reported. The government blames Moscow for a foiled attempt to set fire to a drone factory run by defence company Threod Systems near Tallinn, and its security service says Russian intelligence was also behind an August arson attack on a company building military vehicles for Ukraine. Five crossings along the roughly 340-kilometre border are affected. The Kremlin denies involvement, and Russia's foreign ministry warned Estonia's actions were \"on the verge of unleashing open war\". It's a sign of how sabotage against Europe's defence manufacturers has become a front line of its own.",
'{{WORLD_2_URL}}': 'https://www.aljazeera.com/news/2026/12/1/why-is-estonia-closing-all-border-crossings-with-russia',
'{{ECON_1_FLAG}}': '🏠 PROPERTY · RATES',
'{{ECON_1_HEADLINE}}': 'Home Values Drop 1.7% in November, the Seventh Fall in a Row',
'{{ECON_1_SUMMARY}}': "National home values fell 1.7% in November, Cotality's Home Value Index shows, the seventh monthly fall in a row. Values are now about 8.5% below their peak earlier this year and 5.8% lower than a year ago. Brisbane fell 3.0%, Perth 2.5%, Sydney 2.0% and Melbourne 0.9%. Sales are down too, with about 113,600 homes sold nationally in the three months to November, 28% fewer than a year earlier. Cotality's Tim Lawless says conditions have \"shifted decisively in buyers' favour\" and there's little sign of a floor yet. For trade businesses, falling prices and fewer sales usually mean fewer renovations and pre-sale touch-ups, so it's a good time to lean on commercial and maintenance work. September-quarter GDP figures land at 11:30am today, ahead of the Reserve Bank's next decision on 8 December.",
'{{ECON_1_URL}}': 'https://www.westpaciq.com.au/economics/2026/12/aus-cotality-dwelling-prices-november-2026',
'{{ECON_2_FLAG}}': '⛽ FUEL · DIESEL',
'{{ECON_2_HEADLINE}}': 'Melbourne Petrol Drops Below $2, but Diesel Is Still the Sore Point',
'{{ECON_2_SUMMARY}}': "The national average price of regular unleaded fell 9.8 cents a litre to 202.7 cents in the week to Sunday, Australian Institute of Petroleum figures show, with falls in every state and territory. Victoria had one of the biggest drops, down 12.2 cents to 198.0 cents, and petrol is now under $2 a litre in nearly every capital city. The NRMA expects unleaded to fall below 190 cents over the coming week as wholesale prices keep easing. Diesel is coming down more slowly and was still about 50 cents a litre dearer than petrol in the most recent national figures. If you run diesel utes, trucks, compressors or generators, it's worth holding off on bulk fills where you can and checking that your fuel surcharges still match what you're paying at the bowser.",
'{{TECH_1_FLAG}}': '☁️ AI · AMAZON',
'{{TECH_1_HEADLINE}}': 'Amazon Adds Spending Caps and Hard Rules for AI Agents',
'{{TECH_1_SUMMARY}}': "At its re:Invent conference keynote in Las Vegas on Tuesday, Amazon Web Services announced a set of controls for AI agents, the software that carries out tasks on its own. The main one is AWS Greenlight, now in preview, which enforces rules on an agent from outside the agent so the agent can't change or talk its way around them. AWS also announced spending caps and smart routing for its Bedrock AI service, so a business can put a ceiling on its AI bill and send simpler jobs to cheaper models. It also launched tools that let AI agents make purchases, and its own open-weights AI model called Ergo. Most of this is aimed at big companies, but the same features usually flow into the accounting, booking and job-management software small firms use within a year or so.",
'{{TECH_1_URL}}': 'https://aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates',
'{{TECH_2_FLAG}}': '💳 AI · SQUARE',
'{{TECH_2_HEADLINE}}': "Square's Owner Says It's Building an AI Helper for Small Business Teams",
'{{TECH_2_SUMMARY}}': "Block, the company behind Square payment terminals, used a UBS technology conference on Tuesday to talk about Buzz, its in-house AI tooling, and a product being built on it called Squaremates, previously known as ManagerBot. Block says it's aimed at helping small business teams work together more easily, built into the Square software many cafés, shops and trades already use to take payments and manage staff. Block didn't give a launch date or price for Australia in what was reported. If you already use Square, it's worth watching for it, because AI built into the tools you already pay for is usually the cheapest and least disruptive way to try it.",
'{{ROBOT_1_FLAG}}': '🇸🇮 ROBOTICS · SLOVENIA',
'{{ROBOT_1_HEADLINE}}': "Sunrise Robotics Raises US$40 Million to Put Robot Work Cells on European Factory Floors",
'{{ROBOT_1_SUMMARY}}': "Ljubljana-based Sunrise Robotics announced on 1 December that it has raised US$40 million in a Series A round led by venture firm Atomico, with backing from Plural, Seedcamp, Speedinvest and InMotion Ventures, the venture arm of Jaguar Land Rover. The company builds self-contained robot cells with two arms, designed for factories that make lots of different parts in small batches rather than one product in huge volumes. Before a cell arrives, the team builds a virtual copy of the customer's workstation to set it up. Atomico says its cells have been running in customer production for 18 months, and one cell handles more than 1,000 parts a day. The company has about 60 staff and plans to use the money to hire across Europe and build its first fleet of cells.",
'{{ROBOT_1_URL}}': 'https://www.therecursive.com/slovenian-sunrise-robotics-raises-eur34-5m-series-a-led-by-atomico/',
'{{AUS_1_HEADLINE}}': "Faber-Castell Kids' Sand Gardening Kit Recalled Over Asbestos Risk",
'{{AUS_1_SUMMARY}}': "Faber-Castell's Woodland Forest sand gardening kit has been recalled in Australia because the coloured sand may contain asbestos, the ABC reported on Tuesday. The ACCC says the company hasn't yet recalled three related products in Australia. It's the latest in a run of coloured sand recalls involving children's products. If you bought the kit, stop using it, don't tip it out or vacuum it up, seal it in a bag and follow the recall instructions. For anyone in the trades, it's a reminder that asbestos can turn up in imported products where you'd never expect it, so check the ACCC's Product Safety Australia site if anything on your shelves looks suspect.",
'{{AUS_1_URL}}': 'https://www.abc.net.au/news/2026-12-01/act-faber-castell-gardening-kit-recall-asbestos-coloured-sand/107442654',
'{{AUS_2_HEADLINE}}': 'Greens Back the Australia-EU Free Trade Deal, Clearing Its Path Without the Coalition',
'{{AUS_2_SUMMARY}}': "The Greens say they'll support the Australia-European Union free trade agreement, citing economic and climate grounds, the ABC reported on Tuesday. With Greens votes, the government can get the deal ratified without the Coalition's support, and it's expected to pass in the new year. Meanwhile, Prime Minister Anthony Albanese has distanced his government from Labor's loss in the Victorian election, calling it a verdict on the state party's 12 years in power. For businesses that import European equipment, coatings or parts, lower tariffs could take some cost out of supply once the deal is in force.",
'{{VIC_1_HEADLINE}}': "Wilson Reshapes the Public Service and Drops 'Climate Action' From a Department Name",
'{{VIC_1_SUMMARY}}': "Premier Jess Wilson has announced changes to the structure of Victoria's government departments and appointed new department heads, saying the aim is to restore trust and refocus on keeping people safe, lowering costs and growing the economy. Her government has removed the words \"climate action\" from the name of the department that manages the state's natural resources, saying its focus will be balancing the energy transition and bringing more gas into Victoria. Wilson and deputy Danny O'Brien are running the government on their own until the election result is finalised and a cabinet is sworn in. Plans for the first 100 days include a budget update, reversing the ban on gas appliances in new homes and recruiting 3,000 extra police.",
'{{SCI_1_FLAG}}': '👂 SCIENCE · HEARING',
'{{SCI_1_HEADLINE}}': 'Low Sounds Shake Distant Parts of the Inner Ear at Once, Challenging a Nobel-Winning Theory',
'{{SCI_1_SUMMARY}}': "Researchers at Oregon Health & Science University have found that low-pitched sounds make widely separated parts of the cochlea vibrate at almost the same moment, rather than in one spot, ScienceDaily reported on 30 November. For decades, scientists have understood the cochlea as a kind of piano keyboard, with each pitch peaking at its own position, an idea behind a Nobel Prize and today's cochlear implants. Using a light-based imaging technique called optical coherence tomography on guinea pig ears, plus clever filtering to pick tiny movements out of background noise, the team found low sounds also travel in a more coordinated way. The study, published in Science Advances, doesn't overturn the keyboard idea, but the authors say it could help design cochlear implants that handle low-pitched sounds, like speech and music, better.",
'{{INSIGHT_TITLE}}': 'Set Up an AI Recall Watch for the Gear Your Crew Actually Uses',
'{{INSIGHT_BODY}}': "Yesterday's asbestos recall of a kids' sand kit is a reminder that product recalls happen all the time, and most small businesses only hear about them by accident. Make a simple list of the things your crew relies on every day: respirators and filters, PPE, ladders and harnesses, extension leads, power tools, hoses and fittings, coatings and solvents, including the brand and model. Once a week, paste that list into an AI chat tool along with the latest recalls from the ACCC's Product Safety Australia website, and ask it to flag anything that matches or looks close. It takes five minutes, costs nothing, and it's the kind of record that looks very good if WorkSafe ever asks how you manage equipment safety. Just double-check any match against the official recall notice before you bin anything.",
'{{FACT_1}}': "Georg von Békésy, who won the 1961 Nobel Prize in Physiology or Medicine for showing how sound travels as a wave along the cochlea, started out as a telecommunications engineer at the Hungarian Post Office.",
'{{FACT_2}}': "On Estonia's border with Russia, two medieval fortresses face each other across the Narva River: Hermann Castle on the Estonian side and Ivangorod Fortress on the Russian side.",
'{{FACT_3}}': "Faber-Castell is one of the world's oldest pencil makers. It was founded in 1761 by cabinetmaker Kaspar Faber in Stein, near Nuremberg in Germany, and is still run by the same family.",
'{{JOKE_SETUP}}': "Why did the plumber's apprentice quit after his very first day?",
'{{JOKE_PUNCHLINE}}': "He said the whole job was just too draining.",
'{{CLOSING_QUOTE}}': '"Patience is bitter, but its fruit is sweet."',
'{{CLOSING_ATTR}}': '— Jean-Jacques Rousseau (attributed)',
'{{CLOSING_MESSAGE}}': "Happy Wednesday. It's the first proper hot spell of summer, around 30°C and windy today and about 33°C tomorrow, so start early, keep an eye on recoat windows and look after the crew in the heat. September-quarter GDP figures come out at 11:30am, with home values falling for a seventh month and the Reserve Bank meeting next Tuesday, so it's a week to keep quotes sharp and lean on commercial work. The good news is petrol is finally under $2 in Melbourne. Have a good one, and drink plenty of water.",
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
