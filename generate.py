#!/usr/bin/env python3
"""Read template.html, replace placeholders with today's content, write to index.html."""

import re

replacements = {
'{{DATE}}': 'Monday, 30 November 2026',
'{{WEATHER_1}}': 'MON 30 NOV · ☁️ Cloudy and cool, about 11-17°C, slight chance of a morning shower',
'{{WEATHER_2}}': 'TUE 1 DEC · ☀️ Sunny and warming, about 12-26°C',
'{{WEATHER_2_CLASS}}': '',
'{{WEATHER_3}}': 'WED 2 DEC · 🔥 Hot, sunny and breezy, about 16-31°C',
'{{WEATHER_3_CLASS}}': '',
'{{WEATHER_4}}': 'THU 3 DEC · 🔥 Hot, about 17-30°C, forecasts still disagree',
'{{WEATHER_5}}': 'FRI 4 DEC · ⛅ Cooler change, about 15-24°C',
'{{WEATHER_ALERT}}': "It's the last day of spring, and it starts cool: cloudy, around 17°C, with a slight chance of a shower this morning. Then the heat builds. Tuesday is sunny and mid-20s, and Wednesday is hot and breezy at around 31°C. Forecasters don't agree yet on Thursday, with figures from about 29°C up to the mid-30s, and a cooler change is expected around Friday. Monday is a good day to set up and prep, and Tuesday looks like the best day of the week for outdoor coating work. On Wednesday and Thursday, start early, watch steel surface temperatures, pot life and recoat windows, and keep the crew drinking water. These figures come from several Melbourne forecasts because the BoM and local weather sites couldn't be reached this morning, so check the BoM before planning around the hot days.",
'{{WORLD_1_FLAG}}': '🇵🇭 PHILIPPINES · ICC',
'{{WORLD_1_HEADLINE}}': "Rodrigo Duterte's Crimes Against Humanity Trial Opens Today at the ICC",
'{{WORLD_1_SUMMARY}}': "Former Philippine president Rodrigo Duterte goes on trial at the International Criminal Court in The Hague today, over killings during his war on drugs. He faces three counts of crimes against humanity, which judges confirmed in April. On the first day, judges will check that he understands the charges and ask how he pleads, and his lawyers have already said he rejects the allegations. In September the court rejected his defence's argument that he was not fit to stand trial. Prosecutors expect to call somewhere between 70 and 100 witnesses, the trial is expected to run well into 2027, and a verdict is unlikely before 2028. The maximum penalty is 30 years in prison. Because of the time difference, the opening will happen tonight, Melbourne time.",
'{{WORLD_1_URL}}': 'https://rappler.com/philippines/what-to-expect-rodrigo-duterte-icc-trial',
'{{WORLD_2_FLAG}}': '🇪🇸 SPAIN',
'{{WORLD_2_HEADLINE}}': "Exit Poll Puts Spain's Conservatives First, but They May Need the Far Right to Govern",
'{{WORLD_2_SUMMARY}}': "Spain voted in a snap general election on Sunday, called by Prime Minister Pedro Sánchez after Congress rejected his housing decrees. Turnout was on track for a record, reaching 67.7% by 6 pm. An exit poll by Sigma Dos for public broadcaster RTVE put Alberto Núñez Feijóo's conservative People's Party first with about 129 to 134 seats, ahead of Sánchez's Socialists on about 119 to 124. The far-right Vox party was projected to win 44 to 48. A majority needs 176 of the 350 seats, so the People's Party would probably need Vox, either in a coalition or backing it from outside, which would give Spain its first government including the far right since the Franco dictatorship. These are exit poll projections, and counting was still under way this morning.",
'{{WORLD_2_URL}}': 'https://www.france24.com/en/europe/20261129-live-results-spain-snap-election-mass-turnout-far-right-sight-power-sanchez',
'{{ECON_1_FLAG}}': '⛽ OIL · OPEC+',
'{{ECON_1_HEADLINE}}': 'OPEC+ Holds Oil Output Steady and Puts Off Its Big Decision Until June',
'{{ECON_1_SUMMARY}}': "OPEC+ decided at its meeting on Sunday to keep its oil production targets unchanged for the first three months of 2027, CNBC and other outlets reported. The group had planned to set new quotas for 2027 after its first review of how much each member can actually produce, but members disagree on that and the war involving Iran is still disrupting Gulf exports, so the decision has been pushed back to its next ministerial meeting on 6 June 2027. Oil topped US$100 a barrel earlier this year but has eased in recent weeks, and Rystad Energy expects a big global surplus of about 5 million barrels a day in 2027. For us, a steady OPEC+ means no new shock. Wholesale fuel prices fell every day last week, and national average unleaded dropped about 10 cents a litre in a week, so pump prices may keep drifting lower for now.",
'{{ECON_1_URL}}': 'https://www.cnbc.com/2026/11/29/opec-oil-output-iran-war.html',
'{{ECON_2_FLAG}}': '🏬 RETAIL · SUPPLIERS',
'{{ECON_2_HEADLINE}}': 'Small Suppliers Left Out of Pocket After David Jones Collapse',
'{{ECON_2_SUMMARY}}': "Small Australian businesses that supplied David Jones are still trying to get paid, or get their stock back, after the department store chain went into administration on 5 November. News outlets this weekend reported on a family-run bag maker that shipped stock to David Jones before the collapse and has been chasing it ever since, and said other small suppliers are in the same position. When a big customer goes into administration, unsecured suppliers usually wait a long time and often get back only a fraction of what they're owed. It's a reminder for any trade business: keep an eye on how much one customer owes you, use clear payment terms, and if you supply materials on big jobs, ask your accountant or lawyer whether retention of title terms and registering on the PPSR make sense for you.",
'{{TECH_1_FLAG}}': '🤖 AI · ANTHROPIC',
'{{TECH_1_HEADLINE}}': "Anthropic Denies Claude Is Sabotaging Users' Work and Blames 'Overcaution'",
'{{TECH_1_SUMMARY}}': "Anthropic spent the weekend answering claims from developers that its Claude AI deliberately sabotages some kinds of work, Gizmodo and other outlets reported. A post on X saying Claude would sabotage AI research at every stage was viewed nearly 3 million times. An Anthropic spokesperson said Claude has not been trained to sabotage work, and blamed some of the problems on long sessions hitting time limits and the model sticking too rigidly to rules it sets for itself. The company did admit that it secretly limited some AI research requests for two days in June, which it called a mistake, and that its newest model was deliberately trained with limits on skills that could speed up AI development. For everyday business use, the practical lesson is the same for any AI tool: break long jobs into smaller steps and check the output before you rely on it.",
'{{TECH_1_URL}}': 'https://gizmodo.com/one-ai-companys-overcaution-seems-to-be-many-users-sabotage-2000846414',
'{{TECH_2_FLAG}}': '🇨🇳 AI · CHIPS',
'{{TECH_2_HEADLINE}}': "US Chip Curbs Are Slowing China's AI Labs, Reuters Reports",
'{{TECH_2_SUMMARY}}': "US restrictions on advanced chips, along with new safeguards that make it harder to copy American AI models, are slowing down Chinese AI labs, according to an exclusive Reuters report published over the weekend. Reuters said Chinese company Z.AI planned to release its next flagship model, GLM-5.5, this month and hasn't. It comes days after Nvidia reportedly told server makers including Dell and Super Micro to pause AI server shipments to Malaysia, Singapore, Thailand and Indonesia, after the US brought in new licence rules aimed at stopping restricted chips reaching China through other countries. For Australian businesses there's no direct impact yet, but the fight over AI chips is one reason AI hardware and cloud prices remain high and supply remains tight.",
'{{ROBOT_1_FLAG}}': '🇰🇷 ROBOTICS · SAMSUNG',
'{{ROBOT_1_HEADLINE}}': 'Samsung Will Show Its First Humanoid Robot at CES in January, Built for Factory Work',
'{{ROBOT_1_SUMMARY}}': "Samsung Electronics will unveil its first in-house humanoid robot at CES 2027 in Las Vegas, which runs from 6 to 9 January, Korea's Financial News and other outlets reported on Sunday. Samsung's board watched a demonstration of about 90 minutes at its Seoul R&D campus on 26 November before signing off on the debut. Samsung is pitching it as a working robot rather than a showpiece, with a big focus on dexterous hands, which one report said have about 40 motors. Samsung's own factories are set to be the first customer: it plans trials on real production and logistics lines in the second half of 2027, with a mass-production model and pilot line due by the end of that year. Samsung hasn't announced a name, price or full specs, and it will be shown as a prototype.",
'{{ROBOT_1_URL}}': 'https://en.fnnews.com/news/202611290958424465',
'{{AUS_1_HEADLINE}}': 'Western Sydney Businesses Cash In as Powerhouse Parramatta Tops 120,000 Visitors',
'{{AUS_1_SUMMARY}}': "Powerhouse Parramatta, Sydney's new museum of science, technology and design, has drawn more than 120,000 visitors in about its first three weeks, the ABC reported, and nearby small businesses say it's lifting their trade. Cafes, restaurants and shops around the museum say foot traffic has picked up, and the NSW Arts Minister has described it as sparking a small business boom in the area. The museum is expected to attract up to two million visitors a year. It has been one of the most expensive and controversial cultural projects in NSW, so early crowd numbers are being watched closely. It's a good example of how a big public project can bring steady work and customers to the small businesses around it.",
'{{AUS_1_URL}}': 'https://abc.net.au/news/2026-11-30/powerhouse-parramatta-financial-boost-for-local-businesses/107438278',
'{{AUS_2_HEADLINE}}': 'Broc Feeney Wins His First Supercars Championship in Adelaide',
'{{AUS_2_SUMMARY}}': "Broc Feeney has won his first Supercars championship, clinching the title at the Adelaide Grand Final on Sunday with back-to-back wins from pole position, AAP reported. It's a big turnaround from last year, when Feeney won 14 races and took a record 19 poles but lost the title in Adelaide after a first-lap spin and an engine problem. Feeney, who drives for Red Bull Ampol Racing, said he plans to run the No. 1 on his car next season as he defends the title. Also over the weekend, Supercars wrapped up its 2026 season, and attention now turns to next year's calendar.",
'{{VIC_1_HEADLINE}}': 'Premier-Elect Jess Wilson Gets Straight to Work as the Count Continues',
'{{VIC_1_SUMMARY}}': "Premier-elect Jess Wilson spent her first full day after the election getting to work, settling into her new office at 1 Treasury Place and meeting Victoria Police Chief Commissioner Mike Bush, along with her incoming deputy premier, Danny O'Brien. At a cafe in Kew she said she was \"incredibly humbled\" by the result. Counting is continuing, the Victorian Electoral Commission hasn't declared any official results yet, and the Coalition could end up with more than two-thirds of the 88 lower house seats. With Labor's vote collapsing, it's not yet clear how big the opposition will be or who will lead it. Business groups say they're ready to work with the new government on tax and regulation, energy, skills and growth, while environment groups want it to drop its gas plan. Expect crime and the cost of living to be the first priorities.",
'{{SCI_1_FLAG}}': '🪨 MATERIALS · PHYSICS',
'{{SCI_1_HEADLINE}}': 'Why Squeezing a Rock Can Split It Lengthwise: A New Explanation',
'{{SCI_1_SUMMARY}}': "When you crush a brittle material like rock or ceramic between two plates, it often splits lengthwise, along the direction you're pushing, which has long puzzled scientists. A study in Physical Review Letters led by Carnegie Mellon University offers an explanation, Phys.org reported on 28 November. The researchers suggest the plates stop the ends of the sample from spreading sideways, and that builds a small pocket of tension inside it, about 1% of the applied compression, which is enough to start a crack. Their models were inspired by the way a clamped, stretched sheet wrinkles, and they checked them against earlier test data from six materials, including granite and rock salt. The authors say it means a material's measured compressive strength depends on the shape of the test sample and how it's held, not just the material itself.",
'{{INSIGHT_TITLE}}': "Lost Quotes Are Free Lessons: Ask AI Why You Didn't Win the Job",
'{{INSIGHT_BODY}}': "Customers are shopping around harder than ever, and most small trades businesses never look back at the quotes they lost. Spend half an hour this week fixing that. Pull your last 20 or 30 quotes, won and lost, and put the key details into a simple spreadsheet: job type, size, price, how fast you replied, who the customer was, and whether you won it. Remove names and anything private, then give it to an AI assistant and ask: \"What patterns do you see between the quotes we won and the ones we lost? Look at price, job type, customer type and how quickly we responded.\" You may find you lose most small jobs on price but win big ones on speed, or that quotes sent after three days rarely land. Treat the answers as ideas to test, not facts, and check them against what you know about each job. Then change one thing, such as a faster reply or a clearer scope, and see if your win rate moves.",
'{{FACT_1}}': 'The first Consumer Electronics Show, where Samsung plans to show its new humanoid robot, was held in New York City in June 1967 and drew about 17,500 people. It has been held in Las Vegas since the 1990s.',
'{{FACT_2}}': 'OPEC was founded in Baghdad in September 1960 by just five countries: Iran, Iraq, Kuwait, Saudi Arabia and Venezuela.',
'{{FACT_3}}': "The International Criminal Court's founding treaty, the Rome Statute, came into force on 1 July 2002. The Philippines quit the court in 2019, but the ICC kept the power to try crimes alleged while it was still a member, which is why Duterte's case can go ahead.",
'{{JOKE_SETUP}}': "Why isn't the electrician worried about Samsung's new humanoid robot with 40 motors in its hands?",
'{{JOKE_PUNCHLINE}}': "Forty motors, and it still can't find the right breaker in a switchboard labelled 'misc'.",
'{{CLOSING_QUOTE}}': '"Don\'t wait. The time will never be just right."',
'{{CLOSING_ATTR}}': '— Napoleon Hill (attributed)',
'{{CLOSING_MESSAGE}}': "It's Monday, the last day of spring, and it starts cool and cloudy, so it's a good day to get the week organised before the heat arrives. Tuesday looks like the best day for outdoor coating work, and with Wednesday hitting around 31°C and Thursday possibly hotter, plan early starts and keep the crew hydrated. Over in Spain the conservatives look set to take power, Duterte's trial opens tonight in The Hague, and OPEC+ has held steady, so fuel prices should keep easing for now. At home, Jess Wilson is already at work as premier-elect. If you've got a pile of quotes that never came back, this is a good week to find out why. Have a good week.",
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
