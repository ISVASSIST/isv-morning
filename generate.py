#!/usr/bin/env python3
"""Read template.html, replace placeholders with today's content, write to index.html."""

import re

replacements = {
'{{DATE}}': 'Thursday, 03 December 2026',
'{{WEATHER_1}}': 'THU 3 DEC · 🔥 Hot and sunny, low 30s, very high UV',
'{{WEATHER_2}}': 'FRI 4 DEC · 🌦️ Cooler south-westerly change, mid-20s, a shower or two',
'{{WEATHER_2_CLASS}}': 'rain',
'{{WEATHER_3}}': 'SAT 5 DEC · ⛅ Mostly sunny, mid-20s, early outlook',
'{{WEATHER_3_CLASS}}': '',
'{{WEATHER_4}}': 'SUN 6 DEC · 🌤️ Warmer, high 20s, early outlook only',
'{{WEATHER_5}}': 'MON 7 DEC · ☁️ Cooler, about 20°C, early outlook only',
'{{WEATHER_ALERT}}': "One more hot one. Melbourne is forecast to reach about 31°C today, with the northern suburbs closer to 32-33°C, before cooler south-westerly winds take over on Friday and bring the top back to the mid-20s with a shower or two. Much of mainland Australia is in a severe heatwave this week, but the Bureau says heatwave thresholds won't be reached across most of Victoria thanks to relatively cool nights. For outdoor coating work today, start early, keep an eye on steel temperatures, pot life and recoat windows, and look after the crew with water, shade and sunscreen. Friday's showers could interrupt outdoor jobs, so plan any exterior coating for the morning or move it inside. The weekend and Monday outlook is only indicative, so check the BoM before you lock in plans. (Note: the BoM site couldn't be reached directly for this edition, so these figures come from published reports of its forecast.)",
'{{WORLD_1_FLAG}}': '🇸🇩 SUDAN · UAE',
'{{WORLD_1_HEADLINE}}': "UAE Quits the Four-Nation Group Trying to End Sudan's War",
'{{WORLD_1_SUMMARY}}': "The United Arab Emirates announced on Wednesday that it is leaving the \"Quad\", the group of four countries set up to broker an end to the war in Sudan, effective immediately, Al Jazeera and Reuters reported. The UAE said its priorities, an immediate and unconditional ceasefire and a move to an independent civilian-led government, did not win full agreement from the other members, the US, Saudi Arabia and Egypt. Sudan's army-led government had already refused to deal with the Quad because of the UAE's involvement. US Secretary of State Marco Rubio urged the UAE to keep helping to secure a 60- to 90-day humanitarian ceasefire. The other three members haven't said what happens next, leaving peace efforts in one of the world's worst humanitarian crises looking shakier than ever.",
'{{WORLD_1_URL}}': 'https://www.aljazeera.com/news/2026/12/2/uae-withdraws-from-quad-group-set-up-to-end-war-in-sudan',
'{{WORLD_2_FLAG}}': '🇺🇸 USA · TURKEY',
'{{WORLD_2_HEADLINE}}': 'Trump Says Turkey Will Give Up Russian Missiles to Get F-35 Fighter Jets',
'{{WORLD_2_SUMMARY}}': "US President Donald Trump told reporters in the Oval Office that Turkey has agreed to get rid of its Russian-made S-400 air defence system, clearing the way for it to buy American F-35 fighter jets, The Defense Post and Air & Space Forces Magazine reported. Turkey was thrown out of the F-35 program in 2019 after buying the S-400, and a US law bars any F-35 sale unless the administration certifies to Congress that Turkey no longer has the system. Defense Secretary Pete Hegseth said the removal must be confirmed first, and Ankara hadn't officially confirmed the deal at the time of reporting. Getting Congress to agree could still be difficult, so the jets aren't a done deal yet.",
'{{WORLD_2_URL}}': 'https://thedefensepost.com/2026/12/02/trump-turkey-give-up-s-400/',
'{{ECON_1_FLAG}}': '📉 ECONOMY · GDP',
'{{ECON_1_HEADLINE}}': 'Economy Grows Just 0.3% as Households Shift Spending to Essentials',
'{{ECON_1_SUMMARY}}': "Australia's economy grew 0.3% in the September quarter, below the 0.5% economists expected, and 1.9% over the year, the ABS reported on Wednesday. Business investment was the bright spot, up 6.6% in the quarter on the back of data centres and energy infrastructure, but imports of that equipment dragged on the overall figure. Household spending rose 0.5%, though nearly all of it went on essentials, while spending on discretionary items fell 0.1% and the household saving ratio slipped to 5.1%. Treasurer Jim Chalmers called it \"an important shift to essentials and away from discretionary\", and some economists say the softer result makes another rate rise less likely when the Reserve Bank meets next Tuesday, although inflation is still running at 4.9%. For trades, it's a sign customers will put must-do maintenance ahead of nice-to-have upgrades.",
'{{ECON_1_URL}}': 'https://www.abs.gov.au/media-centre/media-releases/australian-economy-grew-03-september-quarter',
'{{ECON_2_FLAG}}': '⛽ FUEL · DIESEL',
'{{ECON_2_HEADLINE}}': 'Wholesale Fuel Keeps Falling, but Diesel Is Still About 48 Cents Dearer Than Petrol',
'{{ECON_2_SUMMARY}}': "Melbourne's terminal gate (wholesale) prices fell again this week, with Australian Institute of Petroleum figures showing unleaded at 181.4 cents a litre and diesel at 229.7 cents on 1 December, both lower than the previous days. Melbourne had the biggest weekly drop in pump prices of any capital, and petrol is now averaging under $2 a litre, while fuel-price trackers show diesel at the cheapest Melbourne stations sitting at around $2.18. The NRMA's Peter Khoury said the falls are good news before Christmas but warned that renewed fighting in the Middle East could push prices up again. If you run diesel vehicles, compressors or generators, shop around, use a fuel app before filling up, and check that your fuel surcharges still reflect what you're actually paying.",
'{{TECH_1_FLAG}}': '🛡️ AI · CYBERSECURITY',
'{{TECH_1_HEADLINE}}': 'Microsoft Shows How an AI Hacking Tool Breached an Internet Provider in Minutes',
'{{TECH_1_SUMMARY}}': "Microsoft's threat intelligence team has published details of an attack on an unnamed internet service provider that it linked to CyberStrikeAI, an open-source, AI-powered hacking and testing tool, The Hacker News and Infosecurity Magazine reported. Attackers were querying customer records about seven minutes after their first recorded command, and within 13 minutes had planted malicious files on three servers. Microsoft found AI helped coordinate parts of the attack, though a human was still at the controls, and it flagged seven other intrusions with similar patterns across government, retail, telecoms and rail. The practical lesson for small businesses is that attackers now move at machine speed, so turn on two-factor login for email, banking and accounting software, keep devices and routers updated, and don't leave remote access open when you're not using it.",
'{{TECH_1_URL}}': 'https://thehackernews.com/2026/12/microsoft-details-ai-assisted-isp.html',
'{{TECH_2_FLAG}}': '🔍 AI · GOOGLE',
'{{TECH_2_HEADLINE}}': 'Google Backs Down and Adds a Separate Switch to Stop Your Searches Training Its AI',
'{{TECH_2_SUMMARY}}': "Google has reversed a controversial policy that meant the only way to stop your search history being used to train its AI was to turn off search history altogether, Gizmodo and Heise reported. A new standalone setting will let people block future search activity from being used to train its generative AI models, and it will roll out worldwide over the coming months. Privacy groups including the Electronic Frontier Foundation had criticised the original all-or-nothing approach. Google hasn't said the new setting will remove data already collected or used. If you search for customer sites, quotes or supplier details from a business Google account, keep an eye out for the setting when it reaches Australia and decide whether to switch it on.",
'{{ROBOT_1_FLAG}}': '🇨🇳 ROBOTICS · CHINA',
'{{ROBOT_1_HEADLINE}}': "China's Robot Makers Split Over How to Teach Machines: Copy Humans, or Learn by Trial and Error",
'{{ROBOT_1_SUMMARY}}': "Two Chinese robotics bosses clashed in public at Fortune's Brainstorm Tech International conference in Macau over the best way to train robots, Fortune reported on 2 December. Michael Hsu of PaXini AI argued that imitation, where robots learn from recordings of people doing a task, is the fastest method, while Mech-Mind Robotics chief Tianlan Shao argued that most of a robot's real ability comes from learning on its own, and warned that many impressive robot videos are staged. They also disagreed on whether general-purpose AI models from companies like OpenAI and Anthropic will replace specialised robot software. Chinese companies shipped about 95% of the world's humanoid robots in the first half of 2026, according to research firm IDC, so how China settles this debate will shape what factory robots can actually do in the next few years.",
'{{ROBOT_1_URL}}': 'https://fortune.com/2026/12/02/china-robots-training-imitation-reinforcement/',
'{{AUS_1_HEADLINE}}': "Government Rejects Alternative Offer to Fly Australian Astronaut Katherine Bennell-Pegg",
'{{AUS_1_SUMMARY}}': "The federal government has turned down a proposal from commercial space company Vast Space, backed by the European Space Agency, that would have sent Australian astronaut Katherine Bennell-Pegg into space in 2027, the ABC reported on Wednesday. A spokesperson for Science Minister Tim Ayres said the decision relates only to the Vast Space proposal, and that talks with ESA about its EPIC mission, planned for 2028, are still going, describing EPIC as the most cost-effective option for taxpayers. The \"Fly Katherine\" campaign, which says it has raised $6 million and has backing from South Australia, warned the decision could set back Australian human spaceflight by decades. Bennell-Pegg became the first astronaut trained under the Australian flag when she graduated from ESA's astronaut training in 2024.",
'{{AUS_1_URL}}': 'https://www.abc.net.au/news/2026-12-02/government-rejects-alternative-spaceflight-bennell-pegg-offer/107451678',
'{{AUS_2_HEADLINE}}': "Labor Orders a National Review of Its Victorian Election Loss as Chalmers Sticks With Tax Changes",
'{{AUS_2_SUMMARY}}': "Labor's National Executive has agreed to a joint review, with the Victorian branch, of the party's campaign in the state election it lost, the ABC's federal politics coverage reported on Wednesday, with the party's national secretary to lead it. On the same day, Treasurer Jim Chalmers said the government still intends to go ahead with its changes to capital gains tax, discretionary trusts and negative gearing, while the Opposition called the latest GDP figures \"lacklustre\". Prime Minister Anthony Albanese also extended the Tasmanian Freight Equalisation Scheme. If your business is run through a family trust, it's worth asking your accountant now how the proposed trust changes could affect you.",
'{{VIC_1_HEADLINE}}': "Wilson Moves to Repeal Victoria's Treaty and Set Up a New First Nations Department",
'{{VIC_1_SUMMARY}}': "Premier Jess Wilson is preparing to repeal Victoria's Treaty, an election commitment, and plans to set up a standalone First Nations Victoria department that is expected to replace the Treaty body Gellung Warl, the ABC reported on Wednesday. The Aboriginal and Torres Strait Islander flags have also been removed from the premier's press briefing room, which drew criticism from Indigenous leaders, while Wilson says her aim is to unify all Victorians. The moves follow her restructure of the public service earlier this week, and come as the vote count continues in close seats. Wilson and deputy Danny O'Brien are still running the government on their own until the result is finalised and a cabinet is sworn in.",
'{{SCI_1_FLAG}}': '🌡️ SCIENCE · INFRARED',
'{{SCI_1_HEADLINE}}': 'Side-by-Side Quantum Dots Could Make Cheap Infrared Cameras a Reality',
'{{SCI_1_SUMMARY}}': "Chemists at the University of Chicago have built a new kind of infrared sensor that could cost a fraction of today's high-end thermal detectors, Phys.org reported on 1 December. Instead of stacking layers of light-sensitive material, as most sensors do, the team placed two types of tiny crystals called quantum dots side by side on a comb-like pattern of electrodes. That removes the top electrode that normally blocks more than half the incoming light, and the sensors converted up to about 70% of mid-infrared light at 4 micrometres, close to top-of-the-line detectors made with far more expensive methods. They still need cooling, but they kept working after more than a year. The study, published in Nature Photonics, could eventually mean cheaper thermal cameras for jobs like spotting heat loss, electrical faults and moisture.",
'{{INSIGHT_TITLE}}': 'Customers Are Shifting to Essentials: Use AI to Split Every Quote Into Must-Do and Can-Wait',
'{{INSIGHT_BODY}}': "Yesterday's GDP figures showed households are still spending, but on essentials, with discretionary spending going backwards. Commercial and residential clients behave the same way: the must-do work gets approved and the nice-to-have work gets pushed back. Instead of sending one big number, paste your quote and job notes into an AI chat tool and ask it to split the work into two clear options: what has to be done now to protect the asset, meet safety or compliance requirements, or stop corrosion getting worse, and what can wait six or twelve months. Ask it to write a plain-English reason for each line. A two-option quote makes it easier for a client to say yes to something today, and it gives you a ready-made reason to follow up later on the rest. Always check the AI's wording against your own judgement before it goes out.",
'{{FACT_1}}': "Infrared light was discovered in 1800 by astronomer William Herschel, who found that a thermometer placed just beyond the red end of a prism's rainbow got warmer even though no visible light was falling on it.",
'{{FACT_2}}': "Sydney-born oceanographer Paul Scully-Power became the first Australian-born person to go into space when he flew on the Space Shuttle Challenger in October 1984.",
'{{FACT_3}}': "The F-35 is built by Lockheed Martin, and the RAAF's full fleet of 72 F-35A fighters was delivered by the end of 2024, with Australian companies making parts for F-35s around the world.",
'{{JOKE_SETUP}}': "Why did the painter turn up to a 31-degree job wearing two jumpers?",
'{{JOKE_PUNCHLINE}}': "The client asked for a second coat.",
'{{CLOSING_QUOTE}}': '"Do not save what is left after spending, but spend what is left after saving."',
'{{CLOSING_ATTR}}': '— Warren Buffett (attributed)',
'{{CLOSING_MESSAGE}}': "Happy Thursday. It's one more hot day, about 31°C, before a cooler change and a few showers arrive tomorrow, so get the outdoor coating done early and keep the crew hydrated. With GDP growth slowing to 0.3% and customers sticking to essentials, it's a good week to make your quotes easy to say yes to, and the Reserve Bank meets again on Tuesday. Diesel is still well above petrol, so shop around before you fill the ute. Have a good one, and stay cool.",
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
