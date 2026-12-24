# Supply-chain & sales analytics – case studies

> Analyses I ran at Sundrop Brands (Sundrop, Act II, Del Monte). Company data stays private; each case gives the question, the method and the result. [`route_solver.py`](route_solver.py) is a runnable, standalone version of one of the methods.

## Run the demo
```bash
pip install ortools        # optional, for the comparison line
python route_solver.py
```
```
nearest neighbour :   207.2 km
2-opt + Or-opt    :   192.2 km  (0.17 s)
OR-Tools (GLS 5s) :   192.2 km
```
On a 25-shop day (a typical beat) the hand-written 2-opt + Or-opt search with random restarts finds the same route as Google OR-Tools in a fraction of the time. In production it priced **all-India field-sales beats in 36 s** and matched OR-Tools **within 1% on 308 of 311 days**.

## Demand & lost sales
| Question | Method | Result |
|---|---|---|
| Can we forecast quick-commerce demand better than the account team? | SKU × depot model on billed demand, walk-forward backtest on unseen months | **22.3% WAPE vs 27.7%** for the team's plan |
| Why did we lose Blinkit orders – no stock, or no demand plan? | Consumed the demand plan by ordered qty, line by line | **₹2.04 Cr** of lost orders split **65% supply / 35% demand** |
| Do buyers stop ordering after we miss supply? | Ranked repeat-PO demand by DC × SKU | **579 pairs (₹1.65 Cr / month)** that stopped ordering after a miss |
| Where does secondary sell-out run without primary billing? | Matched 28.9 L field order lines to ERP billing at the 7-level SKU key | **4,896 distributor × SKU gaps (₹6.3 Cr)**; 76% traced to stock billed to a neighbour in the same territory |
| Which distributors carry the most money at stake? | Lost SKUs, dormancy and peer gaps, valued in ₹ | **1,727 distributors** ranked for the sales team |
| Is the channel map hiding sales? | Made a 67-area business map the authority for region and channel | **₹3 Cr of vending sales** surfaced from the wrong channels |

## Logistics & inventory
| Question | Method | Result |
|---|---|---|
| Is freight a cost or an investment? | 15 months of plant-to-depot haul, tied to sell-through | **93% of freight earned back** once the stock sells |
| Why did haul cost per tonne rise 39%? | Split lane costs into plant mix vs depot allocation | **60% plant shift, 40% depot allocation** |
| Can snack trucks run fuller? | Weight vs volume fill by lane | **49% → 73%** fill by co-loading raw material, zero capex |
| Is the published fill rate right? | Rebuilt it from ERP lines, fixed the cancelled-qty denominator | Exposed a **~20-point overstatement** (gross 75–84% vs net 99%) |
| How much stock covers the demand plan, per channel? | Value-weighted coverage index per depot × SKU × channel, with ERP reservations given back only to their own channel | **5,100+ ranked action lines, ₹16.6 Cr** for the sales team to sell |

## Field-force analytics
| Question | Method | Result |
|---|---|---|
| Are travel claims real? | Phone GPS of every call vs the shop pin, 300 m rule plus walking-distance checks | **2,108 off-site calls on 286 of 450 rep-days** flagged |
| What should travel pay be? | GPS check-ins → road km, with suspect days held | **204 reps (₹11.9 L / month)** priced, **21%** of suspect days held for review |
| How far apart are a rep's beats? | Browser route scraper packing 9 legs per route, each leg checked against the total | **15,907 beat pairs** for 387 reps, **0 missing**, ~3x faster than pair-by-pair |

<!--AUTO-->
## All results
- Cut quick-commerce forecast error to **22.3% WAPE vs 27.7%** for the team's plan by backtesting a new formula
- Split **₹2.04 Cr** of lost Blinkit orders into **65% supply vs demand** by consuming the plan by ordered qty
- Found **579 DC x SKU pairs (₹1.65 Cr/month)** that stopped ordering after a supply miss by ranking E-Com repeat-PO demand
- Found **4,896 distributor x SKU gaps (₹6.3 Cr)** where secondary booked 3 months running with no primary, by matching 28.9 L Bizom order lines to ERP billing at the 7-level SKU key; traced **76% (₹4.8 Cr)** to stock billed to other distributors in the same territory across **212 territories**; joined distributor closing stock (1.89 L ERP inventory rows) to flag **1,465 gaps** where the distributor already holds stock
- Ranked **1,727 distributors** by **rupees at stake** (lost SKUs, dormant, peer gaps) by building the DARE board
- Showed **93% of freight is earned back** once stock sells by modelling **15 months** of plant-to-depot haul
- Explained a **+39% haul-per-tonne rise** as **60% plant shift, 40% depot allocation** by splitting lane costs
- Found a **zero-capex** way to lift snack truck fill **from 49% to 73%** by weight by co-loading raw material
- Traced every short line to **SKU and depot** across **4 channels, 24 depots** by building fill-rate/OTIF boards; Excel adds **Volume (MT)** from per-SKU weights (Dec-26: 160.8 MT ordered, 143.6 MT billed); added a **day-wise view** on all 3 fill-rate boards (each PO on its invoice day, unbilled POs on expiry day) that ties exactly to the month (Dec-26 E-Com: 49,147 of 65,217 cases, 75.4%); added a **Category → Family → SKU drill** (on screen and as a grouped Excel sheet, **21 categories, 164 families**) on the Sundrop and Del Monte E-Com boards, and **loose-unit** columns on the E-Com and MT boards (SKU, PO and open-PO level) showing pieces that can't ship as a whole case (Dec-26: **24,466** E-Com, **20,469** MT) without changing the fill-rate base
- Automated **₹34.8 Cr** of primary + secondary freight (**4.8% of sales**, Apr-Nov 26) into a nightly Oracle pull and a self-refreshing Pulse decision board (rebuilt in 24 s each night), tying **99.4% of 32k trucks** to the rupee against supply chain's manual files; corrected swapped weight fields (net tonnes now match **99.2% of 59k lines**) and proved every filter with a **10,391-selection** test, 0 mismatches; made **6 filters multi-select** and added a cases view (**70.3 lakh cases**, May-Dec 26) that switches every figure between Rs, tonnes and cases; removed **1,334 tonnes** counted twice at source after matching all **17,161 primary trucks** to the ERP *(in progress)*
<!--/AUTO-->
