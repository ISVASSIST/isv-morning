#!/usr/bin/env python3
"""Read template.html, replace placeholders with today's content, write to index.html."""

import re

replacements = {
'{{DATE}}': 'Tuesday, 01 December 2026',
'{{WEATHER_1}}': 'TUE 1 DEC · ☀️ First day of summer, sunny and warming, about 12-26°C',
'{{WEATHER_2}}': 'WED 2 DEC · 🔥 Hot and sunny, about 16-31°C',
'{{WEATHER_2_CLASS}}': '',
'{{WEATHER_3}}': 'THU 3 DEC · ⛈️ Hot and windy, about 29-32°C, chance of an afternoon storm',
'{{WEATHER_3_CLASS}}': 'rain',
'{{WEATHER_4}}': 'FRI 4 DEC · 🌦️ Cooler change, about 24°C, morning storms then clearing',
'{{WEATHER_5}}': 'SAT 5 DEC · ⛅ Milder after the change, early outlook only',
'{{WEATHER_ALERT}}': "Summer starts today, and it starts nicely: sunny and dry with a top in the mid-20s, which makes today the best day this week for outdoor coating work. Wednesday heats up to around 31°C. Thursday is hot and windy, around 29 to 32°C depending on the forecast, with about a 55% chance of an afternoon thunderstorm. A cooler change arrives Friday with possible morning storms, then it clears. On Wednesday and Thursday, start early, watch steel surface temperatures, pot life and recoat windows, keep the crew drinking water, and keep an eye on the wind and the sky on Thursday afternoon. The BoM site couldn't be reached this morning, so these figures come from other Melbourne forecasts, and they don't fully agree about Thursday and Friday. Check the BoM before you plan around the hot days.",
'{{WORLD_1_FLAG}}': '🇪🇸 SPAIN',
'{{WORLD_1_HEADLINE}}': "Sánchez Concedes Defeat as Spain's Conservatives and Far Right Win a Majority",
'{{WORLD_1_SUMMARY}}': "Spanish Prime Minister Pedro Sánchez has conceded defeat after Sunday's snap election, Al Jazeera and other outlets reported. With almost all votes counted, Alberto Núñez Feijóo's conservative People's Party won about 132 to 134 seats and the far-right Vox party surged to about 52, up from 33, giving the two together a majority in the 350-seat Congress. Sánchez's Socialists came second with about 116 seats. Turnout was a record. Feijóo hasn't yet said whether he'll form an alliance with Vox, but if he does, it would be the first time the far right has been in Spain's government since the Franco dictatorship ended in 1975. Spain is one of Europe's fastest-growing economies, so markets will be watching what a new government means for its budget and housing policies.",
'{{WORLD_1_URL}}': 'https://www.aljazeera.com/news/2026/11/29/exit-poll-puts-spains-conservatives-and-far-right-within-reach-of-majority',
'{{WORLD_2_FLAG}}': '🇫🇷 FRANCE',
'{{WORLD_2_HEADLINE}}': "Paris Appeals Court Upholds Sarkozy's Conviction and Five-Year Sentence in Libya Funding Case",
'{{WORLD_2_SUMMARY}}': "A Paris appeals court on Monday upheld former French president Nicolas Sarkozy's conviction for criminal conspiracy over efforts to get Libyan money for his 2007 election campaign, and kept his five-year prison sentence, Al Jazeera and Euronews reported. The court said he played a \"decisive role\" in the scheme, but cleared him of corruption because of the immunity he had as president at the time. Prosecutors had asked for seven years. Sarkozy's lawyer says he will take the case to France's highest court, the Court of Cassation, and the court said it would not order him back into custody straight away, so he is not expected to return to prison while that appeal is heard.",
'{{WORLD_2_URL}}': 'https://www.aljazeera.com/news/2026/11/30/french-court-rejects-sarkozys-appeal-in-libya-financing-case',
'{{ECON_1_FLAG}}': '🛒 SPENDING · RATES',
'{{ECON_1_HEADLINE}}': 'Household Spending Barely Moves in October as Five Rate Rises Bite',
'{{ECON_1_SUMMARY}}': "Household spending rose just 0.1% in October to about $84.3 billion, the Australian Bureau of Statistics said on Monday, softer than expected after the Reserve Bank's five rate rises this year. Six of the nine spending categories fell. Transport spending dropped 0.5%, with people spending less on flights and new cars, but spending on fuel kept rising because of high petrol and diesel prices. The one bright spot was recreation and culture, up 1.7%, driven mostly by gambling, lotteries and big sporting events. For trade businesses, it's a sign households are getting more careful with big discretionary jobs, so expect customers to shop around harder on price and timing heading into Christmas. A slowing economy also strengthens the case for the Reserve Bank to stop raising rates.",
'{{ECON_1_URL}}': 'https://www.abc.net.au/news/2026-11-30/abs-household-spending-october-2026/107442638',
'{{ECON_2_FLAG}}': '⛽ FUEL · DIESEL',
'{{ECON_2_HEADLINE}}': 'Petrol Keeps Falling, but Diesel Stays the Pressure Point for Small Business',
'{{ECON_2_SUMMARY}}': "Pump prices are still coming down, but diesel remains stubbornly high. The latest national figures show regular unleaded fell 10.5 cents a litre in a week to an average of about 212.5 cents, while diesel fell 7 cents to about 263.6 cents, still more than 50 cents above petrol. The NRMA says lower oil prices since the Middle East ceasefire should keep feeding through to wholesale prices here if the ceasefire holds, and OPEC+ decided at the weekend to keep its output unchanged. For anyone running utes, trucks, compressors or generators on diesel, it's worth timing bulk fills for the cheap part of the weekly price cycle and checking that your quotes and fuel levies still reflect what you're actually paying.",
'{{TECH_1_FLAG}}': '🔍 AI · GOOGLE',
'{{TECH_1_HEADLINE}}': 'Google Adds a Setting to Stop Your Searches Being Used to Train Its AI',
'{{TECH_1_SUMMARY}}': "Google has added a separate setting that lets you keep your Search history switched on but stop your future activity from being used to train its generative AI models, the company announced on its blog on 30 November. Before this, the only way to opt out was to turn Search history off entirely. The setting covers Search, Maps and Shopping, along with services like Flights, Hotels, News and Translate, and it is rolling out worldwide over the coming months, so it may not appear on your account straight away. It only applies to future activity, not searches already collected. If you or your staff use a work Google account to look up suppliers, clients or job details, it's worth checking your Search Services History page once the option appears.",
'{{TECH_1_URL}}': 'https://blog.google/products-and-platforms/products/search/search-services-history-controls/',
'{{TECH_2_FLAG}}': '☁️ AI · AMAZON',
'{{TECH_2_HEADLINE}}': "Amazon's Big Cloud Conference Opens With AI Agents and Its Own Chips Up Front",
'{{TECH_2_SUMMARY}}': "AWS re:Invent, Amazon's biggest annual cloud conference, opened in Las Vegas on Monday and runs until 4 December. OpenAI chief executive Sam Altman is listed to appear at Tuesday's main keynote, and OpenAI has already agreed to use about 2 gigawatts of capacity on Amazon's own Trainium AI chips. Amazon has said it plans to start selling Trainium chips for use outside its own cloud from late 2027, putting it in more direct competition with Nvidia. Most of the expected announcements are about AI agents, meaning software that carries out tasks on its own, along with tighter controls over what those agents are allowed to access. That focus on security and permissions is the part most likely to show up in the business software small firms use over the next year.",
'{{ROBOT_1_FLAG}}': '🇩🇪 ROBOTICS · SIEMENS',
'{{ROBOT_1_HEADLINE}}': "Humanoid Robot Takes Over Parts Feeding on a Siemens Production Line in Germany",
'{{ROBOT_1_SUMMARY}}': "German automation company PIA Automation is testing a humanoid robot on a real production line at Siemens' electronics plant in Amberg, Germany, it announced on 30 November. The robot, AGIBOT's wheeled I-Bot 2.0, takes over a manual job on a relay production line: moving containers of parts, emptying them into the feeding machines and returning the empty containers on a six-minute cycle. It finds its way around using 3D cameras, LiDAR and other sensors. PIA admits the robot still mostly has to be programmed by hand, like a normal industrial robot, and says humanoids will work alongside regular six-axis robots, which still lift more and work faster, rather than replace them. The next step is linking it to the plant's control system so it responds to real-time demand, with full deployment targeted for the first half of 2027.",
'{{ROBOT_1_URL}}': 'https://www.globenewswire.com/news-release/2026/11/30/3411898/0/en/pia-automation-tests-ai-powered-humanoid-robotics-in-real-world-manufacturing-with-siemens.html',
'{{AUS_1_HEADLINE}}': 'Government Quietly Adds a $1,500 Charge to Many Onshore Visa Applications',
'{{AUS_1_SUMMARY}}': "The federal government has added a new $1,500 charge to many visa applications made from inside Australia, the ABC reported on Monday. The charge started on 28 November and applies to partner, student, temporary graduate, child, parent and other family visas lodged onshore. The government says it's meant to stop \"visa-hopping\", where people stay in Australia for long periods by moving from one temporary visa to another, and to push people to apply from overseas instead. A main applicant for a partner visa now pays $13,210, and the graduate visa rises to $7,250. The Coalition says it won't fix the problem, and university leaders and migration experts warn it could hurt international education and families. Employers who rely on graduate visa holders or overseas workers already in the country should factor in the higher cost.",
'{{AUS_1_URL}}': 'https://www.abc.net.au/news/2026-11-30/federal-government-new-visa-fee-1500-for-onshore-applicants/107441992',
'{{AUS_2_HEADLINE}}': 'Flash Flooding Strands Drivers and Shuts Theme Parks on the Gold Coast',
'{{AUS_2_SUMMARY}}': "Intense downpours caused flash flooding across the Gold Coast over the weekend, leading to several rescues, closing the Movie World and Dreamworld theme parks for a time and bringing traffic on the M1 to a standstill. Helensvale recorded about 100mm of rain in two hours, and Pacific Pines recorded around 172mm in 24 hours. Rescue crews and police helicopters helped a woman trapped in her car at Helensvale, two teenagers at Surfers Paradise and a man in the Scenic Rim, and no serious injuries were reported. A meteorologist said the rain wasn't even a storm, just a cloud that sat in one spot with a lot of tropical moisture in the air. Forecasters warn that more short, heavy bursts are possible, and that wet ground means creeks and rivers could rise quickly.",
'{{VIC_1_HEADLINE}}': 'Jess Wilson Sworn In as Victoria\'s 51st Premier, and Puts the Suburban Rail Loop Under Review',
'{{VIC_1_SUMMARY}}': "Jess Wilson was sworn in on Monday as Victoria's 51st premier, and as treasurer, by Governor Margaret Gardner at Government House, the ABC reported. At 36 she is the youngest premier in the state's history and the first woman to win the job at an election. Her Coalition government ends 12 years of Labor rule, and former premier Ben Carroll lost his own seat of Niddrie. Wilson has promised to pause and review the $35 billion Suburban Rail Loop, a big project for many contractors, suppliers and trades across Melbourne's south-east. Counting is still going in some seats. For businesses in Carrum Downs and around the south-east, it's worth watching which projects keep going, which get paused, and what the new government does on tax, regulation and energy.",
'{{SCI_1_FLAG}}': '🦠 MICROBIOLOGY',
'{{SCI_1_HEADLINE}}': "The Door Bacteria Use to Get Food Also Lets In Poison and Antibiotics",
'{{SCI_1_SUMMARY}}': "Researchers at Umeå University in Sweden have found that a protein bacteria use to take in food also lets in poison, Phys.org reported on 30 November. Working with Vibrio cholerae, the bacterium that causes cholera, the team found that a transporter called GlpT, which normally brings in a nutrient called glycerol-3-phosphate, is a main entry route for arsenate, a toxic form of arsenic, and also for the antibiotic fosfomycin. Unexpectedly, the bacteria make less of this transporter when they are crowded together, which means they take in less arsenate and become more resistant. Lead author Emilio Bueno says the bacteria are constantly balancing getting enough food against the risk of what comes in with it. The study, in Science Advances, suggests this weak spot could one day be used to fight infections.",
'{{INSIGHT_TITLE}}': 'Do a 15-Minute Data Check on the AI Tools Your Business Already Uses',
'{{INSIGHT_BODY}}': "Google's new opt-out is a good prompt to check something most small businesses never do: what happens to the information you type into your software. Make a list of every tool where you or your staff enter customer names, addresses, site photos, quotes or prices, including your search engine, email, AI chat assistants, quoting and job management apps, and accounting software. For each one, spend a few minutes in the settings or privacy page looking for words like \"training\", \"improve our models\" or \"data sharing\", and switch it off where you can. Check whether you're on a free plan or a business plan, because business plans often keep your data out of AI training by default. Then set one simple rule for the crew, such as no customer names or full addresses in free AI tools. It costs nothing, it protects your customers, and it gives you a straight answer if a big client asks how you handle their information.",
'{{FACT_1}}': "Vibrio cholerae, the bacterium behind cholera, was first described by Italian anatomist Filippo Pacini in 1854, about 30 years before German scientist Robert Koch, who usually gets the credit, identified it again in 1883.",
'{{FACT_2}}': "Australia starts its seasons on the first day of the month, so summer officially begins on 1 December. Many northern hemisphere countries count summer from the June solstice instead, around three weeks into the month.",
'{{FACT_3}}': "Spain's lower house, the Congress of Deputies, has had 350 seats since the country's first democratic election after Franco in 1977, so a party or group needs 176 to hold a majority.",
'{{JOKE_SETUP}}': "Why did the landscaper switch off Google's new AI training setting the moment it appeared?",
'{{JOKE_PUNCHLINE}}': "He didn't want the robots learning that he searches \"how to start a whipper snipper\" every single spring.",
'{{CLOSING_QUOTE}}': '"Small deeds done are better than great deeds planned."',
'{{CLOSING_ATTR}}': '— Peter Marshall',
'{{CLOSING_MESSAGE}}': "Happy first day of summer. Today is sunny and mid-20s, the best day of the week for outdoor coating work, so make the most of it before Wednesday hits around 31°C and Thursday brings heat, wind and a chance of storms. Jess Wilson starts her first full week as premier with the Suburban Rail Loop under review, households are tightening their belts, and diesel is still well above petrol, so keep an eye on your quotes. Take 15 minutes this week to check what your software does with your customers' data. Have a good Tuesday.",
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
