"""Writes six fake household PDFs into docs/. Same content at every run."""
from datetime import datetime, timezone
from pathlib import Path

from fpdf import FPDF

# One string per page: the first line is the title, then one line per paragraph.
DOCS = {}

DOCS["dishwasher_manual"] = ["""
Brightwave DW-300 Dishwasher - Safety instructions
Read this manual before you use the appliance for the first time, and keep it in a safe place.
The appliance is intended for household use only. Do not use it to wash paint brushes, filters or anything covered in wax.
Children under eight must be kept away unless they are supervised. Keep detergent tablets out of their reach, because they can burn the mouth and the eyes.
Never stand or sit on the open door. The appliance can tip forward and cause injuries.
If the power cord is damaged, it must be replaced by an authorised Brightwave technician. Never repair it with tape.
""", """
Brightwave DW-300 Dishwasher - Installation
Place the appliance on a level floor and adjust the four feet until the door closes without touching the cabinet.
Connect the grey inlet hose to a cold water tap with a three quarter inch thread. The water pressure must be between 0.5 and 8 bar.
The drain hose must be fixed at a height between 40 and 100 centimetres above the floor, otherwise dirty water may flow back into the tub.
Plug the appliance into an earthed socket protected by a 16 ampere fuse. Do not use extension leads or multiple adapters.
Run one empty programme at 65 degrees before the first real load.
""", """
Brightwave DW-300 Dishwasher - Programmes and loading
Eco 50 is the standard programme. It lasts three hours and ten minutes and uses 9.5 litres of water.
Intensive 70 is meant for pots and oven dishes with dried food. Quick 45 cleans lightly soiled plates in half an hour.
Glasses go in the upper basket, pans and large plates in the lower basket. Sharp knives must point downwards in the cutlery drawer.
Do not wash wooden boards, crystal glasses or aluminium pans, which can crack or turn dull.
Check that both spray arms turn freely before you start a programme.
""", """
Brightwave DW-300 Dishwasher - Cleaning and troubleshooting
Clean the filter at the bottom of the tub once a week. Turn it anticlockwise, rinse it under the tap and lock it back in place.
Refill the salt container when the salt light comes on, and descale the appliance every three months.
Error E15 means water has been detected in the base. Switch the appliance off, close the supply tap and call service.
Error E24 means the drain is blocked. Remove food remains from the filter and check that the drain hose is not kinked.
If dishes stay wet, add rinse aid and leave the door slightly open at the end of the programme.
""", """
Brightwave DW-300 Dishwasher - Warranty and service
The DW-300 dishwasher is covered by a warranty of 2 years from the date of purchase shown on your receipt.
The warranty covers manufacturing defects and faulty parts. It does not cover limescale damage, blocked filters or broken baskets.
To request a repair, write to service@brightwave.example.com with the model number, the serial number and a copy of the receipt.
The serial number is printed on a label on the right side of the door frame.
Repairs made by unauthorised persons cancel the warranty.
"""]

DOCS["warranty_leaflet"] = ["""
Brightwave Home Appliances - Your warranty leaflet
Thank you for choosing Brightwave. This leaflet applies to appliances bought from an approved retailer.
Keep your receipt. It is the only proof of purchase we accept, together with the serial number of the appliance.
Registration is optional. You can register online within ninety days to receive safety notices and software updates.
The leaflet does not limit the rights that consumer law gives you against the seller.
""", """
Brightwave Home Appliances - Periods of cover
Dishwashers of the DW-300 range: the warranty lasts 3 years from the day of delivery, for parts and labour.
Induction hobs of the IH-60 range: parts and labour are covered for one year, the glass surface is excluded.
Cooker hoods: one year on the motor and on the lighting.
Small accessories such as filters, hoses and baskets are covered for six months.
An exchanged part is covered until the end of the original period, which is not extended.
""", """
Brightwave Home Appliances - How to make a claim
Write to claims@brightwave.example.com and describe the fault in a few lines. Add a photo when the damage is visible.
A technician will propose a visit within five working days. Someone over eighteen must be present.
If the fault is not covered, the call-out fee of 65 euros is charged to you.
Do not return an appliance to our address without a return number, or the parcel will be refused.
"""]

DOCS["coffee_machine_guide"] = ["""
Copperleaf Aroma 5 Coffee Machine - Getting started
Remove all packaging and rinse the water tank, the drip tray and the milk jug in warm soapy water.
Fill the tank with fresh cold water up to the maximum line. Never fill it with milk, tea or hot water.
On first use, run two full cycles without coffee to flush the pipes.
The machine switches itself off after twenty minutes without activity to save energy.
""", """
Copperleaf Aroma 5 Coffee Machine - Making coffee
Use beans rather than oily or caramel coated blends, which clog the grinder.
Turn the grinder dial to a finer setting if the coffee tastes weak and runs too fast. Choose a coarser setting if it drips slowly.
Press the single cup button once for an espresso of 40 millilitres, twice for a long coffee of 120 millilitres.
Warm the cups on the top plate for a better crema.
""", """
Copperleaf Aroma 5 Coffee Machine - Descaling
Descale when the orange light blinks, or every two months if your water is hard.
Pour one sachet of descaler and half a litre of water into the tank. Place a large bowl under the spouts.
Hold the steam button for five seconds to start. The cycle takes about twenty five minutes and must not be interrupted.
Rinse the tank and run two tanks of clean water afterwards. Never use vinegar, it damages the seals.
""", """
Copperleaf Aroma 5 Coffee Machine - Problems and support
If no coffee comes out, check that the tank is seated correctly and that the bean hopper is not empty.
A loud grinding noise usually means a small stone is stuck among the beans. Unplug the machine and empty the hopper.
Leaks around the drip tray often come from a tray that is full or badly inserted.
For help, contact support@copperleaf.example.org and quote the model name.
"""]

DOCS["rental_contract"] = ["""
Residential rental contract - Parties and premises
This contract is made between Stonefield Property Management, the landlord, and the tenant named in the signature box.
The premises are a two bedroom flat, number 14, Maple Court, with one cellar and one outdoor parking space.
The flat is let unfurnished, apart from the fitted kitchen, the dishwasher and the induction hob.
The tenant declares that the flat will be used as a main residence only.
""", """
Residential rental contract - Term, rent and deposit
The contract starts on 1 March 2026 for a term of three years and renews automatically.
The monthly rent is 940 euros, plus 85 euros of charges for heating of common areas, water and lift maintenance.
Payment is due by the fifth day of each month by standing order.
A security deposit of 1880 euros is paid before the keys are handed over. It is returned within two months after departure, less any sums due.
""", """
Residential rental contract - Use of the premises
The tenant may keep one cat or one small dog, provided the neighbours are not disturbed. Any other animal requires written consent from the landlord.
Smoking is forbidden in the stairwells, the lift and the cellar.
Noise must be reduced between 10 pm and 7 am.
Barbecues with charcoal are not allowed on the balcony. Electric grills are accepted.
Subletting the whole flat or a room, including for short holiday stays, is prohibited.
""", """
Residential rental contract - Maintenance and repairs
The tenant carries out small maintenance: light bulbs, taps, seals, and the yearly cleaning of the ventilation grilles.
The landlord pays for major repairs to the roof, the walls, the pipes inside the walls and the heating system.
The tenant must report any leak or damp patch without delay. Damage made worse by late reporting is charged to the tenant.
Painting in white or cream is allowed. Other colours must be painted over before departure.
""", """
Residential rental contract - Ending the contract
The tenant may leave at any time by giving three months notice by registered letter.
Notice is reduced to one month in case of job loss or a transfer to another town.
An inventory of fixtures is signed on the first and on the last day. Both parties keep a copy.
All keys, including the cellar key and the parking remote control, must be returned on the last day.
Disputes are handled by the local conciliation service before any court action.
"""]

DOCS["home_insurance"] = ["""
Harbor and Pine Insurance - Home policy, summary
Policy number HP-204-7781. This policy insures the contents of a flat of up to 75 square metres and the civil liability of the household.
The annual premium is 214 euros, payable in one instalment or monthly without extra cost.
The maximum paid for contents is 25000 euros. Jewellery and watches are limited to 2000 euros.
Cover starts on the day written on your certificate.
""", """
Harbor and Pine Insurance - Water damage and fire
We cover damage caused by burst pipes, overflowing appliances and leaks from a neighbouring flat.
We do not cover damage caused by lack of maintenance, rising ground water or condensation.
In case of a leak, turn off the water, move your belongings and take photographs before you clean up.
Fire, smoke and explosion are covered, including the cost of temporary housing for up to sixty days.
""", """
Harbor and Pine Insurance - Theft
Theft is covered when there are signs of forced entry, or when the thief used a stolen key.
If you leave the flat empty, lock every door with all its locks and close the ground floor windows.
Bicycles stored in a locked cellar are covered up to 600 euros. Bicycles left in the street are not covered.
A police report is required for every theft claim.
""", """
Harbor and Pine Insurance - Making a claim
Declare a theft within two working days and any other loss within five working days.
Send your declaration to claims@harbor-pine.example.com with photos, invoices and the police report when there is one.
The deductible is 150 euros per claim, and 380 euros for natural disasters.
An expert may visit for losses above 1600 euros. Keep damaged items until the file is closed.
""", """
Harbor and Pine Insurance - Exclusions and cancellation
Damage caused on purpose by an insured person is never covered. Neither are war and nuclear incidents.
Business equipment used to earn a living is excluded unless it is declared on your certificate.
You may cancel at any time after the first year, with thirty days notice, without giving a reason.
If you move, tell us at least two weeks in advance so that cover can follow you.
"""]

DOCS["internet_terms"] = ["""
Larkwire Fibre - Terms of service, your subscription
The Larkwire Home offer includes fibre access up to 500 megabits per second and a wireless router on loan.
The subscription costs 32 euros per month during the first year and 41 euros afterwards.
There is a one off connection fee of 49 euros, charged on the first bill.
The minimum commitment is twelve months from the day the line is activated.
""", """
Larkwire Fibre - The router
The router remains the property of Larkwire. Place it in the open, away from the floor and from microwave ovens.
A steady white light means the connection works. A red light means there is no signal from the fibre.
Restart the router by unplugging it for thirty seconds before you contact support.
The name of the wireless network and its key are printed on the card under the router.
""", """
Larkwire Fibre - Faults and cancellation
Report an outage to help@larkwire.example.org. We aim to restore service within three working days.
If the line stays down for more than five days, the month is refunded in proportion.
To cancel, send a written request. After the commitment period there is no fee.
Return the router within fifteen days of cancellation, otherwise 90 euros is billed.
"""]

out = Path("docs")
out.mkdir(exist_ok=True)
for name, pages in DOCS.items():
    pdf = FPDF(format="A4")
    pdf.creation_date = datetime(2026, 1, 1, tzinfo=timezone.utc)
    for number, page in enumerate(pages, 1):
        title, *paragraphs = page.strip().split("\n")
        pdf.add_page()
        pdf.set_font("Helvetica", "B", 14)
        pdf.multi_cell(0, 10, title, new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", size=11)
        for text in paragraphs:
            pdf.multi_cell(0, 6, text, new_x="LMARGIN", new_y="NEXT")
            pdf.ln(3)
    pdf.output(str(out / f"{name}.pdf"))
    print(f"docs/{name}.pdf: {len(pages)} pages")
