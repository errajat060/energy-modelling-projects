"""Follow the hydrogen: five short stops with three questions each.

Every number stands in one of the projects or case studies. A test compares them.
A question is a choice (first option is the right one), a guess with a slider, or an order.
"""
DAY, HIGH, ALK, FILL, GRID, SITE, HEAT, IRON = (
    "electrolyzer-day-ahead-market-2025", "high-pressure-aem-stack-design", "alkaline-electrolysis-plant-balance", "compressed-hydrogen-bunkering",
    "solar-hydrogen-microgrid-sizing", "hydrogen-pipeline-vs-onsite-germany", "electrolyzer-waste-heat-district-energy", "hydrogen-dri-steel-balance")


def pick(q, options, why, to):
    return {"k": "pick", "q": q, "o": options, "w": why, "to": to}


def guess(q, unit, low, high, step, answer, why, to):
    return {"k": "guess", "q": q, "u": unit, "a": low, "b": high, "s": step, "n": answer, "w": why, "to": to}


def order(q, options, why, to):
    return {"k": "order", "q": q, "o": options, "w": why, "to": to}


PATH = [
    ("power", "Power", [
        pick("When was German power cheapest on average in 2025?", ["Around noon", "Around midnight", "Around seven in the evening"],
             "The hour from 12:00 cost 46 EUR/MWh on average, and the hour from 18:00 cost 141.", DAY),
        guess("How many of the 8,760 hours of 2025 had a price below zero?", "hours", 0, 2000, 10, 573, "Many of them were around noon in spring and summer.", DAY),
        pick("Power gets expensive. What does a flexible hydrogen plant do?", ["It rests, and the tank delivers", "It makes more hydrogen", "It sells its tank"],
             "In my model this lowers the hydrogen cost from 6.24 to 5.84 EUR/kg.", DAY),
    ]),
    ("water", "Electrolyzer", [
        pick("What does an electrolyzer split to make hydrogen?", ["Water", "Air", "Natural gas"], "Electricity splits water into hydrogen and oxygen.", ALK),
        guess("At which load does the alkaline plant need the least electricity per kg, heater included?", "% load", 10, 100, 1, 53,
              "Below that load the stack cools down and needs a heater.", ALK),
        pick("Does high pressure in the stack make hydrogen cheaper in my AEM model?", ["No, it gets more expensive", "Yes, it gets cheaper", "It makes no difference"],
             "It is 6.40 EUR/kg at 35 bar and 4.71 at 1.5 bar.", HIGH),
    ]),
    ("tank", "Tank", [
        guess("A vessel at 27 °C is filled with hydrogen of 7 °C, from 20 to 350 bar. How hot is it inside at the end?", "°C", 30, 200, 1, 112,
              "This is the ideal gas result without heat loss. With real gas data it gets hotter.", FILL),
        pick("Real gas data instead of the ideal gas law: how much hydrogen fits in that vessel?", ["17 % less", "Exactly the same", "17 % more"],
             "At high pressure the ideal gas law promises too much.", FILL),
        guess("An island grid has a peak demand of 6 kW. How much solar power does it need with hydrogen storage?", "kW", 6, 60, 1, 31,
              "The panels must also fill the hydrogen tank for the night.", GRID),
    ]),
    ("move", "Transport", [
        pick("Hydrogen for south-west Germany, from wind and solar power only. What is cheaper in my model?", ["By pipeline from the north-east", "Made next to the user"],
             "It is 5.49 against 9.40 EUR/kg. Storage makes most of the difference.", SITE),
        guess("How much of the German hydrogen core grid will be converted gas pipelines?", "%", 0, 100, 5, 60, "The grid was approved with 9,040 km. About 40 % are new pipelines.", "#case-core-grid"),
        pick("Which liquid could bring hydrogen to Wilhelmshaven by ship?", ["Ammonia", "Sea water", "Diesel"], "Ammonia is 17.8 % hydrogen by mass. The project is still in an early phase.", "#case-wilhelmshaven"),
    ]),
    ("use", "Steel and heat", [
        pick("Hydrogen takes the oxygen out of iron ore. What comes out instead of CO₂?", ["Steam", "Soot", "Natural gas"], "Steam is water, so it can go back to the electrolyzer.", IRON),
        guess("By how much does a heat pump lower the operating cost in the waste heat example?", "%", 0, 60, 1, 21,
              "It lifts the waste heat of the electrolyzer to a useful temperature. The example has four hours.", HEAT),
        order("Put the way of the hydrogen in order.", ["Power", "Electrolyzer", "Tank", "Pipeline", "Steel plant"], "That is the whole way, and you have just followed it.", "#work"),
    ]),
]
