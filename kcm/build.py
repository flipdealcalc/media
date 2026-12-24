import json
nodes=[]
def t(s,bold=False):
    d=[{"type":"BOLD","fontWeightValue":700}] if bold else []
    return {"type":"TEXT","textData":{"text":s,"decorations":d}}
def p(*parts):
    nodes.append({"type":"PARAGRAPH","nodes":[x if isinstance(x,dict) else t(x) for x in parts],"paragraphData":{}})
def h(s): nodes.append({"type":"HEADING","nodes":[t(s)],"headingData":{"level":2}})
def ul(items):
    li=[]
    for it in items:
        if isinstance(it,tuple): parts=[t(it[0],True),t(it[1])]
        else: parts=[t(it)]
        li.append({"type":"LIST_ITEM","nodes":[{"type":"PARAGRAPH","nodes":parts,"paragraphData":{}}]})
    nodes.append({"type":"BULLETED_LIST","nodes":li,"bulletedListData":{"indentation":0}})

p("If your furnace is getting old, noisy or unreliable, a planned furnace replacement in Westfield, IN beats a panicked one on the coldest night of the year. KCM Heating & Cooling is a veteran-owned HVAC company run by Josh and Ian, and we replace furnaces for homeowners in Westfield and across central Indiana. This guide walks through the signs it's time, what a good replacement looks like, and how we keep the process simple.")

h("Signs Your Westfield Furnace May Need Replacing")
p("A furnace rarely fails without warning. Most give you hints for a season or two first. Here are the ones we see most often:")
ul([
 ("Repairs keep coming back. ","If you are calling for service every winter, the money may be better spent on a new system."),
 ("Uneven heat. ","Some rooms stay chilly while others are warm, even after filter changes and vent checks."),
 ("Rising gas bills. ","An aging furnace has to work harder to deliver the same comfort."),
 ("New or louder noises. ","Banging, rattling, squealing or booming at startup are worth a professional look."),
 ("Short cycling. ","The furnace turns on and off over and over without finishing a full heating cycle."),
 ("Yellow or flickering burner flame. ","A healthy gas flame is usually steady and blue. Have a pro check anything else."),
])
p("None of these automatically means you need a new furnace. Sometimes a repair is the right call. That is why we start with an honest inspection and a free written estimate, so you can decide with real information.")

h("Safety First: Gas Smell or CO Alarm")
p("If you ever smell gas (a rotten-egg odor), leave the house right away with everyone in it. Do not flip switches or use anything that could spark. Once you are outside, call your gas utility from outside, and then call us. If a carbon monoxide alarm goes off, get everyone out and call 911. Please do not try to troubleshoot gas lines, burners or wiring yourself. That work belongs with a licensed professional.")

h("What a Good Furnace Replacement Includes")
p("A new furnace is only as good as the installation. When KCM Heating & Cooling handles a furnace replacement in Westfield, we focus on the details that affect comfort, safety and how long the system lasts:")
ul([
 ("Proper sizing. ","We look at your home, not just the old unit's label, so the new furnace is not too big or too small."),
 ("Ductwork check. ","We do our own ductwork and sheet metal, so we can spot leaks, undersized runs or poor transitions and fix them during the install."),
 ("Clean, code-minded install. ","Venting, gas connections and electrical are done right and checked before we leave."),
 ("Thermostat setup. ","We can install or set up a thermostat that matches your new system and walk you through using it."),
 ("A clean work area. ","We treat your home with respect and leave it the way we found it."),
])

h("Flat-Rate Pricing and Financing Through Hearth")
p("Nobody likes surprises on an HVAC bill. We use flat-rate pricing year-round, so the number on your free written estimate is the number you can plan around. If a full replacement does not fit this month's budget, we offer financing through Hearth, which lets you look at monthly payment options before you commit.")

h("Why Westfield Homeowners Call KCM Heating & Cooling")
ul([
 ("Veteran-owned. ","Josh is a Marine Corps veteran, and we run the business with the same discipline and accountability."),
 ("Licensed, bonded and insured. ","You are protected from the first visit to the final walkthrough."),
 ("Straight answers. ","We will tell you if a repair makes more sense than a replacement."),
 ("Happy customers. ","Every customer so far has left us a 5-star Google review."),
 ("Local coverage. ","We serve Westfield, Noblesville, Fishers, Anderson, Pendleton, Lapel and all of central Indiana."),
])

h("Repair, Replace or Upgrade: We Handle It All")
p("Furnace replacement is a big part of what we do, but it is not the only thing. KCM Heating & Cooling also handles furnace and AC repair, AC replacement and new installs, ductwork and sheet metal, thermostats, and light commercial work like rooftop units and small buildings. If your Westfield home or business needs heating or cooling help, one call covers it.")

h("Get a Free Furnace Replacement Estimate in Westfield")
p("Don't wait for a no-heat night. Call KCM Heating & Cooling at ",t("317-914-9353",True)," or fill out the free estimate form at kcmhvac.com. We are veteran-owned, licensed, bonded and insured, with flat-rate pricing year-round and financing available through Hearth. Every customer so far has left us a 5-star Google review, and we'd like you to be next.")

rc={"nodes":nodes}
json.dump(rc,open("rc.json","w"))
words=0
def walk(n):
    global words
    if n.get("type")=="TEXT": words+=len(n["textData"]["text"].split())
    for c in n.get("nodes",[]): walk(c)
for n in nodes: walk(n)
print(words)
