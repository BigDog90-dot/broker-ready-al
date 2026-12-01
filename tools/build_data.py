# Generates data/topics.json and data/questions.json. Edit here, then run: python3 tools/build_data.py
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTLINE_N = "Pearson VUE National/General Content Outline for Brokers, eff. Apr 1, 2025 (pub. #093301, 02/2026)"
OUTLINE_S = "Pearson VUE Alabama State Content Outline for Salespersons and Brokers, eff. Feb 1, 2026 (pub. #093301)"

topics = [
 # id, section, name, broker exam items, cognitive split K/A/An (national only)
 ("N1","national","Real Property Characteristics, Legal Descriptions, and Property Use",10,[2,5,3]),
 ("N2","national","Forms of Ownership, Transfer, and Recording of Title",8,[2,3,3]),
 ("N3","national","Property Value and Appraisal",10,[2,4,4]),
 ("N4","national","Real Estate Contracts and Agency",15,[3,6,6]),
 ("N5","national","Real Estate Practice",12,[5,5,2]),
 ("N6","national","Property Disclosures and Environmental Issues",9,[4,3,2]),
 ("N7","national","Financing and Settlement",8,[3,3,2]),
 ("N8","national","Real Estate Math Calculations",8,[0,3,5]),
 ("S1","state","Purpose of License Law, Rules and Regulation, and Role of Commission",0,None),
 ("S2","state","Licensing Requirements",6,None),
 ("S3","state","License Status",2,None),
 ("S4","state","Broker Licenses, Company Licenses, and Place of Business",6,None),
 ("S5","state","Recovery Fund",1,None),
 ("S6","state","Disciplinary Actions and Process",3,None),
 ("S7","state","Estimated Closing Statement",2,None),
 ("S8","state","Trust Funds",3,None),
 ("S9","state","RECAD",5,None),
 ("S10","state","Violations Which May Result in Disciplinary Actions",12,None),
]
T = [{"id":i,"section":s,"name":n,"examItems":c,"cognitive":(dict(zip(["knowledge","application","analysis"],k)) if k else None),
      "outline": OUTLINE_N if s=="national" else OUTLINE_S} for i,s,n,c,k in topics]
assert sum(t["examItems"] for t in T if t["section"]=="national")==80
assert sum(t["examItems"] for t in T if t["section"]=="state")==40

GEN = "General real estate principle; " 
L36 = "Ala. Code \u00a7 34-27-36"
Q = []
def q(topic, cog, diff, stem, choices, ans, why, src):
    sec = "national" if topic.startswith("N") else "state"
    n = sum(1 for x in Q if x["topic"]==topic)+1
    Q.append({"id":f"{topic}-{n:03d}","section":sec,"topic":topic,"difficulty":diff,"cognitive":cog,
              "stem":stem,"choices":choices,"answer":ans,"why":why,"source":src,"reviewed":False})

# ---------------- NATIONAL ----------------
q("N1","application",2,"A tenant who runs a bakery bolted commercial ovens to the floor of the leased space. When the lease ends, the ovens are best classified as:",
  ["Fixtures that belong to the landlord","Trade fixtures the tenant may remove before the lease ends","Emblements","Real property by annexation that cannot be removed"],1,
  "Items a tenant installs for business use are trade fixtures, removable by the tenant before the lease expires.",GEN+OUTLINE_N+" I.A")
q("N1","analysis",3,"A seller removes a built-in chandelier before closing without mentioning it in the contract. The buyer objects. Which test most strongly supports the buyer?",
  ["The chandelier is personal property because it can be unscrewed","Method of attachment and adaptation show it is a fixture that conveys","Emblements always convey with the land","A bill of sale is required for any light fixture"],1,
  "Courts use method of attachment, adaptation and intent; a wired-in chandelier is a fixture that conveys unless excluded in the contract.",GEN+OUTLINE_N+" I.A")
q("N1","knowledge",1,"Annual crops planted and cultivated by a tenant farmer are called:",
  ["Fixtures","Emblements","Appurtenances","Easements in gross"],1,
  "Emblements are annual crops produced by labor; they are treated as personal property of the person who planted them.",GEN+OUTLINE_N+" I.A")
q("N1","application",2,"A legal description reads: 'the NE 1/4 of the SW 1/4 of Section 12.' How many acres is that parcel?",
  ["160","80","40","10"],2,
  "A section is 640 acres; 1/4 of 1/4 = 640 x 1/4 x 1/4 = 40 acres.",GEN+OUTLINE_N+" I.C; 640 acres per section (rectangular survey system)")
q("N1","application",2,"A neighbor has walked across Lot B for 25 years to reach a lake, openly and without permission. Which interest may the neighbor be able to claim, depending on state law?",
  ["Easement by prescription","Easement appurtenant by express grant","License","Encroachment"],0,
  "Open, notorious, continuous, adverse use for the statutory period can create a prescriptive easement.",GEN+OUTLINE_N+" I.D.2")
q("N1","analysis",3,"A homeowner's new fence sits 2 feet onto the neighbor's lot. What does a survey most likely reveal, and what is the risk to a buyer of either lot?",
  ["An easement in gross; no title risk","An encroachment that can cloud title and should be resolved before closing","A license that ends at sale","A lis pendens"],1,
  "An improvement extending onto another's land is an encroachment, a title issue discovered by survey.",GEN+OUTLINE_N+" I.C.2, I.D.2.c")
q("N1","application",2,"A city rezones a parcel from residential to commercial, but an existing house may stay as is. The house is a:",
  ["Variance","Nonconforming use","Conditional use permit","Spot zoning"],1,
  "A use that was legal before a zoning change and is allowed to continue is a legal nonconforming use.",GEN+OUTLINE_N+" I.D.1.b")
q("N1","knowledge",1,"The government's power to take private property for public use with just compensation is:",
  ["Police power","Escheat","Eminent domain","Taxation"],2,
  "Eminent domain is the taking power; condemnation is the process and just compensation is required.",GEN+OUTLINE_N+" I.D.1.a")

q("N2","application",2,"Three investors take title with equal shares and the right of survivorship, all acquired in one deed at the same time. They hold title as:",
  ["Tenants in common","Joint tenants","Tenants by the entirety","Severalty owners"],1,
  "Joint tenancy requires the four unities (time, title, interest, possession) and carries the right of survivorship.",GEN+OUTLINE_N+" II.A.1")
q("N2","analysis",3,"Two joint tenants own a lot. One sells her interest to a third party. What is the result?",
  ["The sale is void","The buyer becomes a joint tenant with survivorship","The buyer holds as tenant in common with the remaining owner","The remaining owner automatically owns 100%"],2,
  "Conveying a joint tenant's interest breaks the unities for that share; the buyer takes as a tenant in common.",GEN+OUTLINE_N+" II.A.1")
q("N2","knowledge",1,"Which deed gives the grantee the greatest protection?",
  ["Quitclaim deed","Special warranty deed","General warranty deed","Bargain and sale deed without covenants"],2,
  "A general warranty deed carries full covenants of title that cover the entire chain of title.",GEN+OUTLINE_N+" II.B.2")
q("N2","application",2,"A buyer receives a deed but fails to record it. Later the seller deeds the same land to a second buyer who pays value, has no notice, and records first. In a race-notice jurisdiction, who usually prevails?",
  ["The first buyer, because the first deed was delivered first","The second buyer, who took without notice and recorded first","Neither; the deeds cancel out","The seller"],1,
  "Recording gives constructive notice; an unrecorded deed is vulnerable to a later good-faith purchaser who records first.",GEN+OUTLINE_N+" II.B.4.a")
q("N2","application",2,"A property is conveyed 'to Ana for life, then to Ben.' Ben's interest is a:",
  ["Reversion","Remainder","Life estate pur autre vie","Leasehold"],1,
  "A future interest that passes to a third party when the life estate ends is a remainder.",GEN+OUTLINE_N+" II.A.2.c")
q("N2","analysis",3,"A title search shows an unreleased mortgage from 1994 that the seller says was paid off. What is the best way to deliver marketable title?",
  ["Ignore it because it is old","Obtain and record a release (satisfaction) from the lender or pursue a quiet title action","Give a quitclaim deed","Buy an owner's title policy with an exception for it and close"],1,
  "An unreleased lien is a cloud on title; a recorded release or quiet title action clears it.",GEN+OUTLINE_N+" II.B.4.c-d")
q("N2","knowledge",1,"A month-to-month residential lease that renews automatically until notice is given is a(n):",
  ["Estate for years","Periodic estate","Estate at will","Estate at sufferance"],1,
  "A periodic tenancy (period to period) continues for successive periods until proper notice.",GEN+OUTLINE_N+" II.A.3.a")

q("N3","application",2,"An appraiser values a single-family home using recent nearby sales and adjusts each comparable. If a comparable has a pool the subject lacks, the adjustment is:",
  ["Added to the comparable's price","Subtracted from the comparable's price","Applied to the subject's price","Ignored"],1,
  "Adjust the comparable toward the subject: comparable better means subtract (CBS).",GEN+OUTLINE_N+" III.C.1")
q("N3","analysis",3,"A home next to a newly built highway interchange loses value because of noise. This is best classified as:",
  ["Physical deterioration, curable","Functional obsolescence","External (economic) obsolescence","Deferred maintenance"],2,
  "Loss caused by factors outside the property line is external or economic obsolescence, generally incurable.",GEN+OUTLINE_N+" III.C.2.b")
q("N3","application",2,"A house has one bathroom for five bedrooms, which buyers in the area reject. This loss in value is:",
  ["External obsolescence","Functional obsolescence","Physical deterioration","Economic life"],1,
  "Poor design or layout that the market dislikes is functional obsolescence.",GEN+OUTLINE_N+" III.C.2.b")
q("N3","knowledge",1,"Which appraisal approach is usually given the most weight for a 30-year-old church or public library?",
  ["Sales comparison","Income capitalization","Cost approach","Gross rent multiplier"],2,
  "Special-purpose properties rarely sell or produce income, so the cost approach is most reliable.",GEN+OUTLINE_N+" III.C.2")
q("N3","analysis",3,"An investor compares two apartment buildings with the same net operating income. Building A sells at a 6% cap rate and Building B at an 8% cap rate. Which statement is correct?",
  ["A has the lower value","B has the higher value","A has the higher value because value = NOI / cap rate","They have the same value"],2,
  "Value = NOI / cap rate; a lower cap rate produces a higher value for the same NOI.",GEN+OUTLINE_N+" III.C.3")
q("N3","knowledge",1,"The principle that a buyer will pay no more for a property than the cost of acquiring an equally desirable substitute is:",
  ["Conformity","Contribution","Substitution","Highest and best use"],2,
  "Substitution underlies the sales comparison approach.",GEN+OUTLINE_N+" III.A.3")
q("N3","application",2,"A broker prepares a broker price opinion (BPO) for a lender. Which statement is accurate?",
  ["A BPO is the same as a certified appraisal","A BPO estimates price and may not be represented as an appraisal","A BPO may be used for any federally related loan","Only appraisers may estimate price"],1,
  "A BPO is a price estimate by a licensee; it is not an appraisal and should not be presented as one.",GEN+OUTLINE_N+" III.C")
q("N3","analysis",3,"Market value and market price differ when:",
  ["The buyer and seller are typically motivated and informed","The sale is between related parties under pressure","The property is exposed to the open market for a reasonable time","Payment is in cash"],1,
  "Market value assumes an arm's-length sale; a forced or related-party sale can produce a price different from value.",GEN+OUTLINE_N+" III.A.1")

q("N4","knowledge",1,"A contract that has no legal force from the start, such as a contract to commit an illegal act, is:",
  ["Voidable","Void","Unenforceable","Executory"],1,
  "Void contracts lack an essential element, such as a legal purpose, and have no effect.",GEN+OUTLINE_N+" IV.B")
q("N4","application",2,"A 17-year-old signs a purchase agreement for a lot. The contract is:",
  ["Void","Voidable by the minor","Fully enforceable","Illegal"],1,
  "Contracts with minors are generally voidable at the minor's option.",GEN+OUTLINE_N+" IV.B")
q("N4","application",2,"A seller receives an offer and changes the closing date before signing. Legally, the seller has:",
  ["Accepted the offer","Made a counteroffer that rejects the original offer","Created an option","Created a binding contract with the changed date"],1,
  "Any change to an offer is a counteroffer, which terminates the original offer.",GEN+OUTLINE_N+" IV.D.1")
q("N4","analysis",3,"A buyer's offer says it stays open until Friday at 5 p.m. On Thursday the buyer texts the listing agent withdrawing it, before the seller accepts. Result?",
  ["The offer stays open until Friday","The withdrawal is effective because the offer was not yet accepted","The buyer forfeits earnest money","The seller may accept on Friday anyway"],1,
  "An offeror may revoke any time before acceptance is communicated unless consideration was paid to hold it open (an option).",GEN+OUTLINE_N+" IV.D.1, IV.D.6")
q("N4","knowledge",1,"Which type of listing allows the owner to sell the property personally without owing a commission, but pays one broker if any broker procures a buyer?",
  ["Exclusive right-to-sell","Exclusive agency","Open listing","Net listing"],1,
  "Exclusive agency gives one broker the agency but lets the owner sell personally without paying.",GEN+OUTLINE_N+" V.B.1.a")
q("N4","application",2,"A buyer signs a contract; before closing, which interest does the buyer hold?",
  ["Legal title","Equitable title","A leasehold","An easement"],1,
  "Under a sales contract the buyer has equitable title until the deed transfers legal title.",GEN+OUTLINE_N+" IV.D.3")
q("N4","analysis",3,"A contract has a financing contingency. The buyer is denied the loan despite applying in good faith and gives timely notice. The most likely outcome:",
  ["Buyer forfeits earnest money as liquidated damages","Buyer may terminate and recover earnest money per the contract","Seller may sue for specific performance","Broker keeps the deposit as commission"],1,
  "A properly invoked contingency allows termination without default under the contract's terms.",GEN+OUTLINE_N+" IV.D.4")
q("N4","knowledge",1,"The statute of frauds requires which of the following to be in writing to be enforceable?",
  ["A one-month oral lease","A contract for the sale of real estate","An offer to show property","A verbal referral between brokers"],1,
  "Contracts for the sale of an interest in land must be in writing to be enforceable.",GEN+OUTLINE_N+" IV.C.7")
q("N4","analysis",3,"An agency relationship ends automatically in which situation?",
  ["The seller lowers the price","The listed house is destroyed by fire","The broker hires a new assistant","The listing is entered in the MLS"],1,
  "Destruction of the property terminates the agency by operation of law.",GEN+OUTLINE_N+" IV.F")
q("N4","application",2,"A listing agent learns the seller will accept $20,000 less than list. The agent's duty of confidentiality to the seller means:",
  ["The agent must tell all buyers","The agent may not reveal it without the seller's permission","The agent must tell the buyer's agent","The agent may hint at it"],1,
  "Confidential information about the client's bargaining position must be kept confidential.",GEN+OUTLINE_N+" IV.G")
q("N4","analysis",3,"The phrase 'time is of the essence' in a contract means:",
  ["Deadlines are flexible","Performance must occur by the stated dates or the party is in breach","Closing must be within 30 days","Only the buyer must meet deadlines"],1,
  "It makes stated dates material terms; missing them is a breach.",GEN+OUTLINE_N+" IV.C.8")

q("N5","knowledge",1,"Two competing brokerages agree to charge the same commission rate. This is:",
  ["Legal if in writing","Price fixing, an antitrust violation","Allowed for MLS members","Market allocation, which is legal"],1,
  "Agreements among competitors on commission rates are illegal price fixing under the Sherman Act.",GEN+OUTLINE_N+" V.D; Sherman Antitrust Act, 15 U.S.C. \u00a7 1")
q("N5","application",2,"Two brokers agree that one will work only north of the river and the other only south. This is:",
  ["Market allocation (an antitrust violation)","Legal territory planning","Steering","Blockbusting"],0,
  "Dividing markets among competitors is illegal market allocation.",GEN+OUTLINE_N+" V.D; 15 U.S.C. \u00a7 1")
q("N5","application",2,"An agent tells a buyer, 'You'd feel more at home in another neighborhood,' based on the buyer's religion. This is:",
  ["Blockbusting","Steering","Redlining","Puffing"],1,
  "Channeling buyers toward or away from areas based on a protected class is steering.",GEN+OUTLINE_N+" V.C; Fair Housing Act, 42 U.S.C. \u00a7 3604")
q("N5","knowledge",1,"Which is NOT a protected class under the federal Fair Housing Act?",
  ["Familial status","Disability (handicap)","Source of income","National origin"],2,
  "The federal classes are race, color, religion, sex, handicap, familial status and national origin; source of income is not one.",GEN+"42 U.S.C. \u00a7 3604")
q("N5","analysis",3,"An agent who is not an attorney drafts a complex land trust document for a client. The main risk is:",
  ["Antitrust","Unauthorized practice of law","Redlining","Commingling"],1,
  "Preparing legal documents beyond filling in approved forms risks the unauthorized practice of law.",GEN+OUTLINE_N+" V.A.2")
q("N5","application",2,"A property manager collects a tenant's security deposit. Proper handling requires:",
  ["Depositing it in the manager's operating account","Depositing it in a trust or escrow account per law and the management agreement","Giving it to the owner in cash","Holding it in the office safe"],1,
  "Funds of others belong in a trust account; mixing them with business funds is commingling.",GEN+OUTLINE_N+" V.B.3")
q("N5","analysis",3,"A broker's licensee keeps going to unlisted homes with 'Be Rich, Sell Now, Values Are Dropping Because New Neighbors Are Moving In' flyers aimed at a protected class. This is:",
  ["Steering","Blockbusting (panic peddling)","Puffing","Legal prospecting"],1,
  "Inducing sales by claims about entry of a protected class is blockbusting.",GEN+"42 U.S.C. \u00a7 3604(e)")
q("N5","knowledge",1,"A licensee who works under a broker and is paid by commission only, sets her own hours and has a written agreement saying she is not an employee, is usually treated for federal tax purposes as:",
  ["An employee","A statutory nonemployee (independent contractor)","A partner","A subagent"],1,
  "Under IRC \u00a7 3508, licensed real estate agents paid on output with a written contract are statutory nonemployees.",GEN+"26 U.S.C. \u00a7 3508")

q("N6","knowledge",1,"For housing built before 1978, the seller must give buyers a lead-based paint disclosure and, unless waived, how many days to conduct a lead inspection?",
  ["3","7","10","30"],2,
  "Federal rules give purchasers a 10-day opportunity (or agreed period) for a lead risk assessment.",GEN+"42 U.S.C. \u00a7 4852d; 24 CFR Part 35 Subpart A")
q("N6","application",2,"A radioactive gas that seeps from soil into basements and is a leading cause of lung cancer is:",
  ["Asbestos","Radon","Formaldehyde","Carbon monoxide"],1,
  "Radon is a naturally occurring radioactive gas; testing and mitigation are common.",GEN+OUTLINE_N+" VI.B.b")
q("N6","analysis",3,"A buyer's lender requires flood insurance. What most likely triggered this?",
  ["The house is older than 1978","The property is in a special flood hazard area and the loan is federally backed or regulated","The seller declined a home warranty","The appraisal was below price"],1,
  "Federally regulated loans on property in a special flood hazard area require flood insurance.",GEN+OUTLINE_N+" VI.B.e")
q("N6","application",2,"Under CERCLA (Superfund), liability for cleanup of hazardous waste can fall on:",
  ["Only the party that dumped it","Current and past owners, even if they did not cause it","Only the government","Only the listing broker"],1,
  "CERCLA imposes strict, joint and several liability that can reach current owners.",GEN+"42 U.S.C. \u00a7 9607")
q("N6","knowledge",1,"Friable asbestos is most dangerous because:",
  ["It glows in the dark","It crumbles and releases fibers into the air","It leaks into groundwater","It causes radon"],1,
  "When asbestos is friable (crumbly), fibers become airborne and can be inhaled.",GEN+OUTLINE_N+" VI.B.b")
q("N6","analysis",3,"A licensee notices water stains on a ceiling that the seller says came from an old, fixed leak. The best course is to:",
  ["Say nothing because Alabama is caveat emptor","Disclose what is known and recommend inspection rather than vouch for the repair","Paint over the stains","Tell the buyer the roof is new"],1,
  "Licensees must not misrepresent or conceal known defects; recommending inspection limits risk.",GEN+OUTLINE_N+" VI; see also Ala. Code \u00a7 34-27-36(b)(3)")

q("N7","knowledge",1,"Under TRID, the Closing Disclosure must be received by the borrower at least how many business days before consummation?",
  ["1","3","7","10"],1,
  "The CFPB rule requires the Closing Disclosure at least 3 business days before consummation.",GEN+"12 CFR \u00a7 1026.19(f)")
q("N7","application",2,"A lender gives the Loan Estimate within how many business days of receiving a loan application?",
  ["3","5","7","10"],0,
  "The Loan Estimate must be delivered or mailed within 3 business days of application.",GEN+"12 CFR \u00a7 1026.19(e)")
q("N7","analysis",3,"A title company pays a listing agent $200 for each client the agent refers, with no services performed. This violates:",
  ["TILA","RESPA Section 8 (kickbacks)","ECOA","The statute of frauds"],1,
  "RESPA Section 8 bars fees or things of value for referrals of settlement service business.",GEN+"12 U.S.C. \u00a7 2607")
q("N7","knowledge",1,"A clause that lets the lender demand full payment if the property is sold is a(n):",
  ["Acceleration clause only","Alienation (due-on-sale) clause","Defeasance clause","Prepayment clause"],1,
  "The alienation or due-on-sale clause lets the lender call the loan on transfer.",GEN+OUTLINE_N+" VII.A")
q("N7","application",2,"A loan with payments that pay only interest, leaving the full principal due at the end, is:",
  ["Fully amortized","A term (straight) loan with a balloon of principal","A graduated payment loan","A reverse mortgage"],1,
  "Interest-only payments leave the entire principal due at maturity.",GEN+OUTLINE_N+" VII.A")
q("N7","knowledge",1,"Under the Equal Credit Opportunity Act, a lender may NOT deny credit because the applicant:",
  ["Has insufficient income","Receives public assistance income","Has a low credit score","Has high debt"],1,
  "ECOA prohibits discrimination based on receipt of public assistance, among other bases.",GEN+"15 U.S.C. \u00a7 1691")

q("N8","application",2,"A lot measures 220 ft by 396 ft. How many acres is it? (43,560 sq ft = 1 acre)",
  ["1.5","2.0","2.5","3.0"],1,
  "220 x 396 = 87,120 sq ft; 87,120 / 43,560 = 2.0 acres.","Math; 43,560 sq ft/acre per Pearson VUE AL Candidate Handbook (#093300) math notes")
q("N8","application",2,"A house sells for $260,000 with a 6% total commission. The listing brokerage gets half, and the listing agent gets 70% of that. What does the listing agent earn?",
  ["$5,460","$7,800","$10,920","$15,600"],0,
  "$260,000 x 6% = $15,600; half = $7,800; 70% of $7,800 = $5,460.","Math")
q("N8","analysis",3,"An investment property produces $54,000 annual NOI. Similar properties sell at a 7.5% cap rate. What is the indicated value?",
  ["$405,000","$540,000","$720,000","$750,000"],2,
  "Value = NOI / rate = $54,000 / 0.075 = $720,000.","Math")
q("N8","analysis",3,"Annual taxes of $1,825 are paid in arrears for the calendar year. Closing is March 31 and the seller owns the day of closing. Using a 365-day year, what is the seller's debit?",
  ["$450","$455","$1,370","$1,375"],0,
  "Jan 1-Mar 31 = 90 days; $1,825 / 365 = $5.00 per day; 90 x $5.00 = $450 debit to seller (credit buyer).","Math; proration method per Pearson VUE handbook math notes (question states 360/365 and who owns closing day)")
q("N8","application",2,"A buyer gets an 80% loan on a $300,000 home and pays 2 discount points. How much are the points?",
  ["$4,800","$6,000","$2,400","$600"],0,
  "Loan = $240,000; 2 points = 2% of the loan = $4,800.","Math")
q("N8","analysis",3,"A seller wants to net $190,000 after paying a 5% commission and $3,500 in other closing costs. What is the minimum sale price (nearest dollar)?",
  ["$203,184","$203,500","$199,500","$200,000"],0,
  "($190,000 + $3,500) / (1 - 0.05) = $193,500 / 0.95 = $203,684? Check: $193,500 / 0.95 = $203,684.21.","Math")
Q[-1]["choices"]=["$203,684","$203,500","$199,500","$200,000"]
Q[-1]["why"]="($190,000 + $3,500) / (1 - 0.05) = $193,500 / 0.95 = $203,684 (rounded)."
q("N8","analysis",3,"A house bought for $180,000 sold for $207,000. What was the percentage of profit?",
  ["13%","15%","27%","87%"],1,
  "Profit $27,000 / cost $180,000 = 0.15 = 15%.","Math")
q("N8","application",2,"A rectangular room is 15 ft by 18 ft. Carpet costs $3.60 per square yard. What is the cost?",
  ["$108","$972","$324","$270"],0,
  "15 x 18 = 270 sq ft; 270 / 9 = 30 sq yd; 30 x $3.60 = $108.","Math; 9 sq ft per sq yd")

# ---------------- STATE (Alabama) ----------------
q("S2","knowledge",1,"To apply for an Alabama broker license (not reciprocal), how long must the applicant have held an active salesperson license?",
  ["12 of the last 24 months","24 of the 36 months immediately before applying","36 of the last 48 months","5 years"],1,
  "Broker applicants need an active salesperson license for at least 24 of the 36 months before applying.","Ala. Code \u00a7 34-27-32(d)(1); Pearson VUE AL Candidate Handbook #093300")
q("S2","knowledge",1,"The minimum age to hold an Alabama real estate license is:",
  ["18","19","21","No minimum"],1,
  "Licensees must be at least 19 years old.","Ala. Code \u00a7 34-27-32(a)(4)")
q("S2","application",2,"A salesperson finishes the 60-hour broker prelicense course on March 1 but has not passed the exam by September 15. Under the candidate handbook she must:",
  ["Simply rebook the exam","Retake the prelicense course and be authorized again","Apply for a waiver from Pearson","Take only the state portion"],1,
  "Authorization lasts six months from course completion; after that the course must be retaken.","Pearson VUE AL Candidate Handbook #093300 (Broker applicants; Retaking the exam)")
q("S2","application",2,"An active licensee renewing for a new license period must complete how many hours of approved continuing education, and by when?",
  ["10 hours by August 31","15 hours by September 30 of the final year of the license period","15 hours by December 31","30 hours by October 1"],1,
  "15 clock hours of approved CE by September 30 of the final year; otherwise the license goes inactive October 1.","Ala. Code \u00a7 34-27-35(j)(1)")
q("S2","analysis",3,"A licensee files the renewal form and fees on September 20 of the final year of the license period. What happens?",
  ["The license lapses","The license renews, but a late penalty is added to the renewal fees","No penalty, since September 30 is the deadline","The license goes inactive automatically"],1,
  "Filing September 1 through 30 renews the license with a penalty added; the on-time deadline is August 31. Missing September 30 makes it inactive October 1.","Ala. Code \u00a7 34-27-35(g)")
q("S2","application",2,"An Alabama license expired at midnight September 30. The licensee does nothing for 13 months. The license is now:",
  ["Inactive and renewable","Lapsed, subject to requirements for those never licensed (barring a hardship ruling)","Revoked","Automatically reinstated"],1,
  "An expired license may be renewed within 12 months; after that it is lapsed.","Ala. Code \u00a7 34-27-35(i)")
q("S2","knowledge",1,"A licensee changes home or business address. Written notice to the Commission is due within:",
  ["10 days","30 days","60 days","At next renewal"],1,
  "Licensees must notify the Commission in writing of an address change within 30 days.","Ala. Code \u00a7 34-27-35(h)")

q("S3","knowledge",1,"A licensee asks to put her license on inactive status. Which statement is true?",
  ["She may still list property if her broker approves","No act requiring a license may be performed under an inactive license","Inactive licenses never need renewal","The broker keeps the license on display"],1,
  "Inactive licenses are held at the Commission and no licensed activity is allowed.","Ala. Code \u00a7 34-27-32(k); \u00a7 34-27-35(i)")
q("S3","application",2,"A licensee activates an inactive license for the first time in a license period. How many approved CE hours are required to activate?",
  ["None","6","15","30"],2,
  "Activation for the first time in a license period requires 15 clock hours of approved CE.","Ala. Admin. Code r. 790-X-2-.13")
q("S3","application",2,"Which license change carries NO fee under the license law?",
  ["Change of qualifying broker","Changing from active to inactive status","Change of business location","Changing from inactive to active status"],1,
  "Changes cost $25 each, but going from active to inactive has no fee.","Ala. Code \u00a7 34-27-34(b)(6)")
q("S3","analysis",3,"A salesperson leaves Broker A on Monday and Broker B files the transfer the same day. She has a showing Tuesday; the new license has not been issued. She should:",
  ["Show the property under Broker B","Not perform licensed acts until the new active license is issued","Show it under Broker A","Show it as an unlicensed assistant"],1,
  "After changing qualifying brokers, no licensed act may be performed until a new active license is issued.","Ala. Code \u00a7 34-27-34(e)")

q("S4","knowledge",1,"How many locations may one person serve as qualifying broker for?",
  ["One","Two, if in the same county","Up to three","Unlimited"],0,
  "No person may serve as qualifying broker at more than one location.","Ala. Code \u00a7 34-27-32(h)")
q("S4","application",2,"A broker wants to be qualifying broker for two companies. Which is required?",
  ["Nothing extra","Written consent of all the companies, a copy filed with the Commission, and both companies sharing the same address","A second broker exam","A $5,000 bond"],1,
  "Serving more than one company requires written consent, filed with AREC, and the same company address.","Ala. Code \u00a7 34-27-32(i)")
q("S4","application",2,"A company's qualifying broker dies. Within what time may the company designate someone to apply as temporary qualifying broker?",
  ["10 days","30 days","60 days","6 months"],1,
  "The company license becomes invalid, and within 30 days the company may designate a temporary qualifying broker.","Ala. Code \u00a7 34-27-32(l)")
q("S4","analysis",3,"A temporary qualifying broker license is granted after the qualifying broker's death. How long may the company operate under it?",
  ["30 days","90 days","No more than six months after issuance","One year"],2,
  "The company may operate under the temporary qualifying broker for no more than six months.","Ala. Code \u00a7 34-27-32(l)")
q("S4","application",2,"A company opens a second office across town. It needs:",
  ["Nothing; one license covers all offices","A branch office license with a qualifying broker licensed at that address","Only a new sign","Approval from the local board of Realtors"],1,
  "Each separate location needs a company or branch license, supervised by a qualifying broker licensed there.","Ala. Code \u00a7 34-27-32(h)")
q("S4","knowledge",1,"Who is responsible for supervising licensees at a branch office?",
  ["Only the branch qualifying broker","Only the company qualifying broker","The branch and company qualifying brokers share equal responsibility","The Commission"],2,
  "Branch and company qualifying brokers share equal responsibility for licensees assigned to the branch.","Ala. Code \u00a7 34-27-32(h)")
q("S4","analysis",3,"A qualifying broker never gives new agents any orientation and does not review the contract forms they use. Under AREC rules this is:",
  ["Acceptable if agents are experienced","Failure to properly supervise","Only a matter for the local board","A recovery fund issue"],1,
  "Failing to orient new licensees and to ensure forms are reviewed are listed supervision failures.","Ala. Admin. Code r. 790-X-3-.15(9), (13)")
q("S4","application",2,"Where must an active salesperson's license certificate be kept?",
  ["With the salesperson","With the qualifying broker, publicly displayed at the address on the certificate","At the Commission","In the MLS file"],1,
  "Certificates are kept by the qualifying broker and publicly displayed at the licensed address.","Ala. Code \u00a7 34-27-35(a)")

q("S5","knowledge",1,"The maximum the Recovery Fund will pay on claims arising out of the SAME transaction, regardless of the number of claimants, is:",
  ["$10,000","$25,000","$50,000","$100,000"],1,
  "Claims from the same transaction are capped at $25,000 in the aggregate.","Ala. Code \u00a7 34-27-31(b)(3)")
q("S5","knowledge",1,"Total Recovery Fund payments on judgments against any one licensee may not exceed:",
  ["$25,000","$50,000","$100,000","No limit"],1,
  "Payments for claims against any one person are capped at $50,000 in the aggregate.","Ala. Code \u00a7 34-27-31(b)(2)")
q("S5","analysis",3,"A licensee sells his own house and misrepresents its condition. The buyer wins a judgment. Can the buyer recover from the Recovery Fund?",
  ["Yes, up to $25,000","No; the fund does not cover a licensee acting on his own behalf regarding his own property","Yes, up to $50,000","Only if the licensee is inactive"],1,
  "The fund is not obligated for acts of a licensee acting on his own behalf (or for a spouse, child or parent) on property in which they have an interest.","Ala. Code \u00a7 34-27-31(b)(1)")
q("S5","application",2,"If the Commission pays a claim from the Recovery Fund for a licensee, the licensee:",
  ["Owes nothing","May have all licenses terminated and must repay the amount plus 12% interest before getting a new license","Pays only court costs","Can discharge the debt in bankruptcy and keep the license"],1,
  "Licenses may be terminated; a new license may be refused until repaid in full plus 12% interest; bankruptcy does not relieve this.","Ala. Code \u00a7 34-27-31(e)(6)")

q("S6","knowledge",1,"For each violation of the license law, the Commission may impose a fine of:",
  ["$50 to $1,000","$100 to $2,500","$100 to $5,000","$500 to $10,000"],2,
  "Fines range from $100 to $5,000 (raised from $2,500 by Act 2025-380).","Ala. Code \u00a7 34-27-36(a)(2)a; AREC summary of Act 2025-380")
q("S6","application",2,"A licensee wants to appeal a final Commission order. She must file a notice of appeal within:",
  ["10 days","30 days after the date of the final order","60 days","90 days"],1,
  "Findings are final unless notice of appeal is filed within 30 days of the final order, with a $200 appeal bond.","Ala. Code \u00a7 34-27-38(a)")
q("S6","analysis",3,"During an appeal of a Commission decision to suspend a license, the suspension:",
  ["Is automatically stayed","Stays in effect unless the court grants a stay; the appeal is not a supersedeas","Ends","Becomes a fine"],1,
  "An appeal does not act as supersedeas, though the court may stay the decision.","Ala. Code \u00a7 34-27-38(b)")
q("S6","application",2,"An application for rehearing must be filed within how many days of receiving notice of the decision?",
  ["15","30","45","60"],1,
  "Rehearing applications are due within 30 days; if the Commission does not act within 30 days of filing, it is deemed denied.","Ala. Code \u00a7 34-27-37(d)")
q("S6","knowledge",1,"Besides fines, which is a penalty the Commission may impose on a licensee?",
  ["Jail time","Requiring an approved education course, a public reprimand, or suspension or revocation","Seizing the licensee's home","Barring MLS membership"],1,
  "Penalties include fines, extra education, public reprimand, and suspension or revocation.","Ala. Code \u00a7 34-27-36(a)(2)")

q("S7","knowledge",1,"The AREC estimated closing statement rule applies to which kind of transaction?",
  ["Any commercial lease","A single-family residential sales transaction","Only new construction","Only cash sales"],1,
  "Rule 790-X-3-.04 is written for single-family residential sales transactions.","Ala. Admin. Code r. 790-X-3-.04")
q("S7","application",2,"What must the statement contain?",
  ["Only the commission amount","The licensee's best estimates of all costs the consumer may have at closing and their approximate amounts","The lender's rate sheet","The appraised value"],1,
  "It must show best estimates of the consumer's closing costs and approximate amounts.","Ala. Admin. Code r. 790-X-3-.04")
q("S7","analysis",3,"Who keeps the licensee's copy of the signed estimated closing statements, and must a cooperating broker keep both the buyer's and the seller's?",
  ["The licensee alone; yes both","The statements go in the licensee's qualifying broker's file; a cooperating broker need not keep both sides","The Commission; no","The lender; yes both"],1,
  "Retaining each licensee's own statements in the qualifying broker's file is sufficient; cooperating brokers need not keep both sides.","Ala. Admin. Code r. 790-X-3-.04")
q("S7","application",2,"How does the consumer acknowledge receipt of the estimated closing statement?",
  ["Verbally","By signing the form","By email only","No acknowledgment is required"],1,
  "The rule requires the consumer to acknowledge receipt by signature on the form.","Ala. Admin. Code r. 790-X-3-.04")
q("S8","knowledge",1,"Trust funds must be held in a separate federally insured account in a financial institution located:",
  ["Anywhere in the U.S.","In Alabama","In the county of the property","At the Commission"],1,
  "Funds belonging to others must be in a separate federally insured account at a financial institution located in Alabama.","Ala. Code \u00a7 34-27-36(b)(8)b; Ala. Admin. Code r. 790-X-3-.03(1)")
q("S8","application",2,"A buyer hands an agent $2,000 cash as earnest money with an offer. When must it be deposited?",
  ["When the offer is accepted","Immediately","Within 3 business days","At closing"],1,
  "Cash (U.S. currency) must be deposited immediately.","Ala. Admin. Code r. 790-X-3-.03(3)")
q("S8","application",2,"An earnest money check comes with an offer; the contract form is silent on when to deposit. When must it be deposited?",
  ["Immediately on receipt","When the offer becomes a contract","Within 10 days","At closing"],1,
  "If the contract does not specify, a check is deposited when the offer becomes a contract.","Ala. Admin. Code r. 790-X-3-.03(3)")
q("S8","analysis",3,"A sale falls through and buyer and seller both demand the earnest money. The qualifying broker may disburse it only:",
  ["To the seller, as liquidated damages","To the buyer, because the deal failed","Under a written agreement signed by all parties, a court order, or by depositing it with the court (interpleader)","After 30 days to whoever asks first"],2,
  "Disputed trust funds move only by written agreement of all parties or court order; interpleader is allowed.","Ala. Admin. Code r. 790-X-3-.03(5), (7)")
q("S8","knowledge",1,"After a sale closes, trust funds must be disbursed to the proper parties within:",
  ["3 business days","7 business days of consummation","30 days","At the broker's discretion"],1,
  "Trust funds must be disbursed within 7 business days of consummation, unless the rule says otherwise.","Ala. Admin. Code r. 790-X-3-.03(5)")
q("S8","application",2,"Records of funds belonging to others must be kept for at least:",
  ["1 year","3 years","5 years","7 years"],1,
  "Licensees must keep complete records of funds of others for at least three years.","Ala. Code \u00a7 34-27-36(b)(8)c")

q("S9","knowledge",1,"Under Alabama law, before a written agency agreement is signed, a licensee working with a consumer is considered a:",
  ["Buyer's agent","Seller's subagent","Transaction facilitator","Dual agent"],2,
  "From initial contact until a written agency agreement exists, the licensee is a transaction facilitator.","Ala. Code \u00a7 34-27-82(b)")
q("S9","application",2,"When must the RECAD (Real Estate Brokerage Services Disclosure) be provided to a prospective buyer?",
  ["At closing","As soon as reasonably possible, before confidential information is disclosed and at least before providing any brokerage service such as showing a property","Only when an offer is written","Only if the buyer asks"],1,
  "The disclosure is due as soon as reasonably possible and before any brokerage service, including showing a property.","Ala. Code \u00a7 34-27-82(c); Ala. Admin. Code r. 790-X-3-.13(2)")
q("S9","application",2,"A buyer refuses to sign the RECAD form. The licensee should:",
  ["Stop working with the buyer","Note on the form that the consumer declined to sign","Sign it for the buyer","Report the buyer to AREC"],1,
  "Consumers are not required to sign; the licensee notes the refusal on the form.","Ala. Admin. Code r. 790-X-3-.13(2)")
q("S9","analysis",3,"Which situation does NOT require the RECAD disclosure?",
  ["Showing a home to an individual buyer","Listing an individual's home","Selling land to a limited liability company","Writing an offer for a married couple"],2,
  "Transactions with corporations, LLCs, partnerships, trusts and governmental entities are excepted.","Ala. Code \u00a7 34-27-82(d)")
q("S9","analysis",3,"After October 1, 2025, two agents at the same company represent the buyer and the seller in the same sale. If the qualifying broker designates them in writing, they are:",
  ["Limited consensual dual agents","Designated single agents, each representing only his or her own client","Transaction facilitators","Subagents"],1,
  "Act 2025-380 created designated single agency; a designated single agent is not a dual agent.","Ala. Code \u00a7 34-27-82(g) (Act 2025-380); AREC Designated Single Agency whitepaper (Sept 2025)")
q("S9","application",2,"Under current Alabama law, dual agency exists only when:",
  ["Two agents in one company represent opposite sides","One licensee, with informed written consent of all parties, represents both buyer and seller","A broker co-brokes with another firm","The buyer has no agent"],1,
  "Dual agency is now limited to one licensee representing both parties with informed written consent.","Ala. Code \u00a7 34-27-81(8); \u00a7 34-27-85(c); Act 2025-380")
q("S9","knowledge",1,"A written brokerage agreement is required before a licensee:",
  ["Shows a property to a consumer","Lists a property for sale or submits an offer on a consumer's behalf for compensation","Answers questions at an open house","Hands out a RECAD form"],1,
  "A consumer need not sign an agreement to see property, but one is required before listing or submitting an offer.","Ala. Code \u00a7 34-27-82(e)")
q("S9","application",2,"How often must the qualifying broker explain the company's agency disclosure office policy to licensees, and how long is the signed acknowledgment kept?",
  ["Once at hiring; 1 year","At least once a year; 3 years","Every renewal; 5 years","Never; it is optional"],1,
  "The policy is explained at least yearly; each licensee's signed acknowledgment is retained for three years.","Ala. Code \u00a7 34-27-83")

q("S10","application",2,"A listing agent's yard sign is on a property without the owner's consent. This is:",
  ["Allowed if the property is in the MLS","A violation of license law","Allowed for 48 hours","Only an HOA matter"],1,
  "Placing a sign on property without the owner's consent is a prohibited act.",L36+"(b)(9)")
q("S10","application",2,"A broker accepts a listing in which the seller gets $250,000 and the broker keeps anything above that. In Alabama this is:",
  ["Allowed if in writing","A prohibited net listing","An exclusive agency listing","Allowed for land only"],1,
  "Brokers may not accept net listings.",L36+"(b)(19)")
q("S10","application",2,"A salesperson receives a $1,000 bonus directly from a builder for selling a spec home. Why is this a violation?",
  ["Builders may never pay bonuses","A salesperson may accept compensation only from his or her qualifying broker","It is not reported to the MLS","It exceeds 3%"],1,
  "Salespersons and associate brokers may accept compensation only from their qualifying broker.",L36+"(b)(14)")
q("S10","analysis",3,"An agent's ad shows her name in large type and the company name in much smaller type at the bottom. Under the 'prominently' standard, the company name must be:",
  ["Anywhere in the ad","In a font size equal to or larger than any other name, text or logo (other than terms like 'for sale' or 'for lease')","At least 8-point","Only in the ad's web link"],1,
  "\"Prominently\" means a font equal to or larger than any other name, text or logo, other than 'for sale' or 'for lease'.",L36+"(b)(15)")
q("S10","application",2,"A written listing agreement says it lasts 'until the property sells.' This violates the law because:",
  ["Listings must be 90 days","A listing must include a fixed expiration date","Listings must be recorded","Only the seller can sign it"],1,
  "Failing to include a fixed date of expiration in a written listing is a violation.",L36+"(b)(24)")
q("S10","analysis",3,"An agent persuades a buyer to break a signed contract on House A so the agent can sell him a house with a bigger commission. This is:",
  ["Legal if the buyer agrees","Inducing a party to break a contract for the licensee's personal gain","Puffing","A net listing"],1,
  "Inducing a breach to substitute a new contract for personal gain is prohibited.",L36+"(b)(13)")
q("S10","application",2,"A broker pays a portion of a commission to an unlicensed friend for finding a buyer. This is:",
  ["Allowed under $500","A violation; compensation may be shared only with licensees or an MLS","Allowed if disclosed","Allowed for out-of-state friends"],1,
  "Paying or dividing compensation with anyone other than a licensee or MLS is prohibited.",L36+"(b)(11)")
q("S10","analysis",3,"A licensee plans to buy, through her LLC, a property her company has listed. She must:",
  ["Do nothing special","Disclose her intention to acquire an interest to the owner (and give timely written disclosure of her personal interest to all parties)","Resign her license first","Get AREC approval"],1,
  "Licensees must disclose intent to acquire an interest and give prior written disclosure of personal interest.",L36+"(b)(17); Ala. Code \u00a7 34-27-84(a)(6)")
q("S10","knowledge",1,"A developer offers a raffle for a free lot to people who tour a subdivision with a licensee. Under license law this is:",
  ["Allowed with a permit","Prohibited: offering free lots or conducting lotteries to influence a purchase","Allowed if no purchase is required","Only a federal issue"],1,
  "Offering free lots or lotteries to influence purchases is a listed violation.",L36+"(b)(23)")
q("S10","application",2,"A qualifying broker must keep copies of contracts, leases, listings and other transaction records for:",
  ["1 year","3 years","5 years","Permanently"],1,
  "Qualifying brokers or companies must keep transaction records for three years.",L36+"(b)(30)")
q("S10","analysis",3,"A licensee acting for both buyer and seller never got written consent from either party. Which violation is clearest?",
  ["Commingling","Acting for more than one party without the knowledge and written consent of all parties","Blind ad","Net listing"],1,
  "Acting for more than one party without everyone's knowledge and written consent is prohibited.",L36+"(b)(7); Ala. Code \u00a7 34-27-85(c)")
q("S10","application",2,"At the time an offer is presented, a licensee must inform the buyer or seller that:",
  ["The agent's commission split","They will be expected to pay certain closing costs and the approximate amount","The other side's bottom line","The appraised value"],1,
  "Failing to inform of expected closing costs and their approximate amount when an offer is presented is a violation.",L36+"(b)(21)")
q("S10","analysis",3,"A licensee knows the house has a hidden foundation crack that a reasonable buyer would weigh heavily, but the seller asks the agent to stay quiet. The licensee:",
  ["May stay quiet because Alabama is caveat emptor","Must disclose the known latent defect to the potential buyer","Must withdraw only","May disclose only if asked"],1,
  "Licensees may not fail to disclose a known latent structural defect that would be significant to a reasonable buyer, despite caveat emptor for sellers.",L36+"(b)(3)")

# ---------------- ROUND 2 ADDITIONS ----------------
FH = GEN+"Fair Housing Act, "
# N1
q("N1","application",2,"The owner of Lot A has a recorded right to cross Lot B to reach the public road. Lot B is the:",
  ["Dominant tenement","Servient tenement","Tenement in gross","Appurtenant estate"],1,
  "The parcel burdened by an easement is the servient tenement; the parcel that benefits is the dominant tenement.",GEN+OUTLINE_N+" I.D.2.b")
q("N1","analysis",3,"A developer splits one tract and sells the back parcel, which now has no access except across the retained front parcel. No easement was written. The back owner will most likely claim an:",
  ["Easement by necessity","License","Easement in gross","Encroachment"],0,
  "When a division of land leaves a parcel landlocked, courts generally imply an easement by necessity across the retained land.",GEN+OUTLINE_N+" I.D.2.b")
q("N1","knowledge",1,"A metes-and-bounds description must begin at a:",
  ["Section corner only","Point of beginning, and it closes by returning to that point","Benchmark","Base line"],1,
  "The description starts at a point of beginning (POB), follows bearings and distances, and returns to the POB.",GEN+OUTLINE_N+" I.C.1")
q("N1","knowledge",1,"Which method of legal description refers to a recorded subdivision plat map?",
  ["Metes and bounds","Rectangular survey","Lot, block and subdivision","Street address"],2,
  "Lot, block and subdivision descriptions point to a plat recorded in the public records.",GEN+OUTLINE_N+" I.C.1")
q("N1","application",2,"A standard township in the rectangular survey system contains how many acres?",
  ["640","5,760","23,040","36,000"],2,
  "A township is 36 sections of 640 acres each: 36 x 640 = 23,040 acres.",GEN+OUTLINE_N+" I.C.1; 640 acres per section")
q("N1","knowledge",1,"When an owner dies with no will and no heirs, title passes to the state under the power of:",
  ["Eminent domain","Escheat","Police power","Taxation"],1,
  "Escheat returns the property to the state when there is no legal owner or heir.",GEN+OUTLINE_N+" I.D.1.a")
q("N1","analysis",3,"A subdivision's recorded covenants require a 2,000-square-foot minimum house, while city zoning allows 1,200. A buyer plans a 1,500-square-foot house. Which controls?",
  ["Zoning, because it is public law","The more restrictive covenant, which is enforceable by the other owners","Neither, since they conflict","Whichever was adopted first"],1,
  "Private deed restrictions can be stricter than zoning; where they conflict, the more restrictive rule controls.",GEN+OUTLINE_N+" I.D.2.a")
# N2
q("N2","knowledge",1,"Co-ownership available only to a married couple, with survivorship, in states that recognize it, is:",
  ["Tenancy in common","Joint tenancy with unequal shares","Tenancy by the entirety","Community property"],2,
  "Tenancy by the entirety is held by spouses as a single unit with the right of survivorship.",GEN+OUTLINE_N+" II.A.1")
q("N2","analysis",3,"Which lien generally takes priority over earlier-recorded mortgages?",
  ["A mechanic's lien","A judgment lien","A lien for unpaid real property taxes","A vendor's lien"],2,
  "Real property tax liens are superior to other liens regardless of recording date.",GEN+OUTLINE_N+" II.A.4")
q("N2","analysis",3,"A neighbor has used a strip of Ana's land for 30 years with Ana's permission. The neighbor claims title by adverse possession. Result?",
  ["Succeeds, because 30 years is long enough","Fails, because permissive use is not hostile","Succeeds if taxes were paid","Fails only if Ana was out of state"],1,
  "Adverse possession requires actual, open, hostile, exclusive and continuous use; permission defeats hostility.",GEN+OUTLINE_N+" II.B.3.b")
q("N2","application",2,"A grantor signs a deed and puts it in a drawer. He dies before giving it to the grantee. Was title transferred?",
  ["Yes, once signed","No; a deed is not effective without delivery and acceptance","Yes, if notarized","Yes, if recorded later by the heirs"],1,
  "A valid deed must be delivered to and accepted by the grantee during the grantor's life.",GEN+OUTLINE_N+" II.B.1")
q("N2","application",2,"A tenant pays base rent and also pays property taxes, insurance and maintenance. This lease is a:",
  ["Gross lease","Net lease","Percentage lease","Graduated lease"],1,
  "In a net lease the tenant pays operating expenses in addition to rent.",GEN+OUTLINE_N+" II.A.3.c")
# N3
q("N3","application",2,"A rental has monthly rent of $1,800 and sells at a gross rent multiplier of 110. What is its indicated value?",
  ["$16,364","$180,000","$198,000","$216,000"],2,
  "Value = GRM x monthly rent = 110 x $1,800 = $198,000.",GEN+OUTLINE_N+" III.C.3")
q("N3","application",2,"A building costing $240,000 has a 40-year economic life. Using straight-line depreciation, what is the annual depreciation?",
  ["$4,000","$6,000","$8,000","$10,000"],1,
  "$240,000 / 40 years = $6,000 per year.",GEN+OUTLINE_N+" III.C.2.a")
q("N3","analysis",3,"Using the cost approach: replacement cost new is $300,000, accumulated depreciation is $60,000, and the land is worth $80,000. What is the indicated value?",
  ["$240,000","$320,000","$300,000","$380,000"],1,
  "$300,000 - $60,000 = $240,000 for the improvement; add the $80,000 land = $320,000.",GEN+OUTLINE_N+" III.C.2")
q("N3","application",2,"A modest house sits in a neighborhood of much more expensive homes, and its value is lifted by its surroundings. This is the principle of:",
  ["Regression","Progression","Conformity","Anticipation"],1,
  "Progression: the worth of a lesser property is increased by proximity to better ones. Regression is the reverse.",GEN+OUTLINE_N+" III.A.3")
q("N3","knowledge",1,"Which is NOT one of the four tests of highest and best use?",
  ["Legally permissible","Physically possible","Financially feasible","Most popular with neighbors"],3,
  "The tests are legally permissible, physically possible, financially feasible and maximally productive.",GEN+OUTLINE_N+" III.A.3")
q("N3","knowledge",1,"Which federal law created the framework for state-certified and licensed appraisers in federally related transactions?",
  ["RESPA","FIRREA (Title XI)","ECOA","TILA"],1,
  "Title XI of FIRREA requires appraisals for federally related transactions to be by state-licensed or certified appraisers.",GEN+OUTLINE_N+" III.B.2; 12 U.S.C. \u00a7 3331 et seq.")
q("N3","analysis",3,"The sales comparison, cost and income approaches produce three different values. The appraiser's final step is to:",
  ["Average the three","Reconcile them, weighting the most reliable approach for the property type","Choose the highest","Ask the client"],1,
  "Reconciliation weighs the reliability of each indication to reach a final value conclusion; it is not a simple average.",GEN+OUTLINE_N+" III.B.1")
# N4
q("N4","knowledge",1,"A contract in which one or both parties still have obligations to perform is:",
  ["Executed","Executory","Implied","Void"],1,
  "Executory contracts have unperformed duties; executed means fully performed.",GEN+OUTLINE_N+" IV.A")
q("N4","application",2,"A buyer pays the owner $500 for the exclusive right to buy a property at a set price within 60 days. If the buyer decides not to buy:",
  ["The buyer is liable for damages","The buyer owes nothing more; only the owner is bound","The owner must refund the $500","A broker commission is due"],1,
  "An option is a unilateral contract: the optionor must sell if the optionee exercises, but the optionee need not buy.",GEN+OUTLINE_N+" IV.D.6")
q("N4","application",2,"Seller Sam assigns his purchase contract to Dee, and everyone agrees in writing that Dee replaces Sam and Sam is released from all liability. This is a:",
  ["Simple assignment","Novation","Ratification","Rescission"],1,
  "A novation substitutes a new party and releases the original party; a simple assignment does not release the assignor.",GEN+OUTLINE_N+" IV.C.3")
q("N4","analysis",3,"The seller refuses to close on a unique property after a valid contract. Which remedy would the buyer most likely seek?",
  ["Specific performance","Reformation","Novation","Rescission by the seller"],0,
  "Because every parcel is unique, courts may order specific performance requiring the seller to convey.",GEN+OUTLINE_N+" IV.D.5")
q("N4","analysis",3,"A contract says the seller's sole remedy if the buyer defaults is to keep the earnest money. This clause is:",
  ["A liquidated damages provision","An escalation clause","A contingency","A lis pendens"],0,
  "Pre-agreed damages for default, often the earnest money, are liquidated damages.",GEN+OUTLINE_N+" IV.D.2")
q("N4","application",2,"An agent holds the client's earnest money check for a week before turning it over to the broker. Which fiduciary duty is most directly at issue?",
  ["Obedience","Accounting","Disclosure","Confidentiality"],1,
  "Accounting requires prompt and proper handling of money or property of the client.",GEN+OUTLINE_N+" IV.G; Ala. Code \u00a7 34-27-84(a)(4)")
q("N4","analysis",3,"A broker lists a house without the owner's authority. When the owner learns of it, she accepts the benefit of a sale and does not object. The agency was created by:",
  ["Express agreement","Ratification","Estoppel only","Operation of law"],1,
  "Ratification occurs when a principal approves an unauthorized act after the fact.",GEN+OUTLINE_N+" IV.F")
q("N4","analysis",3,"A listing agent is the seller's agent. The seller dies during the listing term. In general, the agency:",
  ["Continues with the heirs","Terminates by operation of law","Converts to an open listing","Must be completed by the broker"],1,
  "Death of the principal generally terminates the agency relationship by operation of law.",GEN+OUTLINE_N+" IV.F")
q("N4","application",2,"A buyer's agent secretly accepts $1,000 from the builder for steering her client to a home. This breaches the duty of:",
  ["Loyalty","Obedience","Reasonable care","Reasonable skill"],0,
  "Taking a secret payment from a third party puts the agent's interests ahead of the client's.",GEN+OUTLINE_N+" IV.G; Ala. Code \u00a7 34-27-85(a)(1)")
q("N4","analysis",3,"Under an open listing, Broker A shows a buyer the house. The buyer later buys directly from the owner using A's information. Is A likely owed a commission?",
  ["No, since open listings pay only the first to close","Yes, if A was the procuring cause of the sale","No, since the owner sold it","Only if the buyer signed an agency agreement"],1,
  "The broker whose efforts set in motion the chain of events that produce the sale is the procuring cause.",GEN+OUTLINE_N+" V.B.1.b")
q("N4","knowledge",1,"For an option contract to bind the owner to keep the offer open, it must be supported by:",
  ["A survey","Consideration paid for the option","A broker's signature","Recording"],1,
  "Option consideration makes the owner's promise to hold the offer open enforceable.",GEN+OUTLINE_N+" IV.D.6")
q("N4","knowledge",1,"Under an installment (land) contract, the buyer typically holds:",
  ["Legal title immediately","Equitable title while the seller keeps legal title until paid","No interest","A life estate"],1,
  "The buyer gets possession and equitable title; the seller generally keeps legal title until the contract is paid.",GEN+OUTLINE_N+" IV.D.6")
# N5
q("N5","application",2,"A landlord has a no-pets policy. A tenant with a disability needs an assistance animal. The landlord must:",
  ["Enforce the policy","Consider a reasonable accommodation to the policy","Raise the deposit","Terminate the lease"],1,
  "The Fair Housing Act requires reasonable accommodations in rules and policies for persons with disabilities.",FH+"42 U.S.C. \u00a7 3604(f)(3)(B)")
q("N5","knowledge",1,"Housing for older persons may lawfully exclude families with children if it is occupied solely by persons 62 or older, or if:",
  ["Half the units have a person 50 or older","At least 80 percent of occupied units have a person 55 or older and it shows intent to serve 55+","Any unit has a senior","It is owned by a nonprofit"],1,
  "The 55-and-older exemption needs 80 percent occupancy by a person 55 or older, published policies and age verification.",FH+"42 U.S.C. \u00a7 3607(b)(2)")
q("N5","application",2,"A rental ad reads: 'Quiet building, perfect for young professionals, no kids.' This ad:",
  ["Is fine because it describes the building","Violates fair housing law by indicating a preference based on familial status","Is allowed for buildings under 4 units","Is allowed if the owner lives there"],1,
  "Ads may not indicate a preference or limitation based on a protected class, including familial status.",FH+"42 U.S.C. \u00a7 3604(c)")
q("N5","application",2,"A property manager's primary duty to the owner is best described as:",
  ["Maximizing the tenants' comfort","Carrying out the management agreement to meet the owner's goals, including net operating income","Setting rent without owner input","Buying supplies at cost"],1,
  "The manager is the owner's agent and must pursue the owner's objectives within the management agreement.",GEN+OUTLINE_N+" V.B.3")
q("N5","analysis",3,"Two large brokerages agree not to cooperate with a discount brokerage's listings. This is:",
  ["Legal business judgment","A group boycott, a form of illegal restraint of trade","Fair housing steering","Legal if in writing"],1,
  "Competitors agreeing to exclude another competitor is a group boycott, a per se antitrust violation.",GEN+OUTLINE_N+" V.D; 15 U.S.C. \u00a7 1")
q("N5","knowledge",1,"A licensee who is not a member of the National Association of REALTORS\u00ae may:",
  ["Use the REALTOR\u00ae title","Not call himself or herself a REALTOR\u00ae","Use it in Alabama only","Use it with a broker's permission"],1,
  "REALTOR\u00ae is a registered membership mark; only NAR members may use it.",GEN+"NAR membership mark policy")
q("N5","analysis",3,"A broker uses $3,000 from a client's escrow to cover personal expenses and plans to repay it next month. This is:",
  ["Commingling only","Conversion of the client's funds","A permitted short-term loan","A fiduciary advance"],1,
  "Using another's money for one's own purposes is conversion, a more serious breach than commingling.",GEN+OUTLINE_N+" V.B.3; Ala. Code \u00a7 34-27-36(b)(8)")
q("N5","knowledge",1,"A lender refuses to make loans in a neighborhood because of the racial makeup of its residents. This is:",
  ["Steering","Redlining","Blockbusting","Puffing"],1,
  "Redlining is denying credit or insurance to an area because of the characteristics of the people who live there.",GEN+"42 U.S.C. \u00a7 3605")
q("N5","analysis",3,"An owner sells her third single-family house without a broker or discriminatory ads, and refuses a buyer because of religion. If she instead lists with a broker, what changes?",
  ["Nothing; she is always exempt","The owner's exemption is lost when a broker is used, so the Act applies","The broker may discriminate","The exemption widens"],1,
  "The limited owner exemption does not apply when a real estate broker or agent is used, or with discriminatory ads.",FH+"42 U.S.C. \u00a7 3603(b)(1)")
q("N5","knowledge",1,"A Fair Housing complaint may be filed with HUD within how long of the alleged discriminatory act?",
  ["30 days","6 months","1 year","5 years"],2,
  "HUD complaints must be filed within one year; a private civil suit may be filed within two years.",FH+"42 U.S.C. \u00a7\u00a7 3610(a)(1)(A)(i), 3613(a)(1)(A)")
# N6
q("N6","knowledge",1,"Sellers and agents must keep a signed lead-based paint disclosure for at least:",
  ["1 year","3 years","5 years","10 years"],1,
  "The lead disclosure records must be kept for three years from the sale or lease start.",GEN+"40 CFR \u00a7 745.113(c); 24 CFR \u00a7 35.92(c)")
q("N6","analysis",3,"The seller of a 1960 house never gave the lead pamphlet or disclosure, and the listing agent knows. Who is responsible?",
  ["Only the seller","The agent is also responsible unless he or she ensures compliance","Only the buyer","The lender"],1,
  "Agents must ensure compliance and may be liable if the disclosure requirements are not met.",GEN+"40 CFR \u00a7 745.115")
q("N6","application",2,"Which pre-1978 housing is exempt from the federal lead-based paint disclosure rule?",
  ["A single-family home","A zero-bedroom efficiency (studio) unit","A duplex","A townhouse"],1,
  "Zero-bedroom dwellings, such as efficiencies, are exempt; so are foreclosure sales and housing certified lead-free.",GEN+"40 CFR \u00a7 745.101")
q("N6","knowledge",1,"A Phase I environmental site assessment typically includes:",
  ["Soil borings and lab testing","Records review, site visit and interviews, without sampling","Remediation","A closing disclosure"],1,
  "Phase I is non-invasive: historical records, a visual inspection and interviews. Sampling is Phase II.",GEN+"ASTM E1527; 40 CFR Part 312")
q("N6","analysis",3,"A buyer wants to qualify for CERCLA's innocent landowner protection. What must the buyer do before purchase?",
  ["Nothing","Conduct all appropriate inquiries into prior ownership and use, commonly a Phase I assessment","Pay a deposit","Record an affidavit"],1,
  "All appropriate inquiries before acquisition are a requirement for liability defenses under CERCLA.",GEN+"42 U.S.C. \u00a7 9601(35); 40 CFR Part 312")
q("N6","knowledge",1,"The most effective primary control for household mold is:",
  ["Painting over it","Controlling moisture","Raising the heat","Opening windows once a year"],1,
  "Mold needs moisture; fix the water source and dry materials quickly.",GEN+"U.S. EPA, A Brief Guide to Mold, Moisture and Your Home")
q("N6","knowledge",1,"EPA recommends fixing a home when radon is at or above:",
  ["1 pCi/L","2 pCi/L","4 pCi/L","10 pCi/L"],2,
  "EPA's action level is 4 picocuries per liter, and it advises considering action between 2 and 4.",GEN+"U.S. EPA, A Citizen's Guide to Radon")
q("N6","application",2,"A property in a 100-year floodplain has what annual chance of flooding?",
  ["100 percent","10 percent","1 percent","0.1 percent"],2,
  "The 100-year flood has a 1 percent chance of occurring in any year; it is the basis of the special flood hazard area.",GEN+OUTLINE_N+" VI.B.e; FEMA")
q("N6","analysis",3,"A buyer plans to fill a wetland to build. What federal approval is typically needed?",
  ["None for private land","A Clean Water Act Section 404 permit from the Army Corps of Engineers","A HUD permit","A FEMA flood map revision only"],1,
  "Discharging fill into jurisdictional wetlands generally requires a Section 404 permit.",GEN+"33 U.S.C. \u00a7 1344")
q("N6","application",2,"In Alabama, a property condition disclosure form for a used home is:",
  ["Required by statute for every sale","Not required by state statute; common forms are voluntary","Required only if the buyer is a veteran","Required for all brokers to prepare"],1,
  "Alabama is caveat emptor for used homes; the Alabama REALTORS\u00ae form is voluntary, though known latent defects must not be concealed.","Alabama REALTORS\u00ae Property Condition Disclosure Form (use is voluntary); Moore v. Prudential, 849 So. 2d 914 (Ala. 2002); Ala. Code \u00a7 34-27-36(b)(3)")
# N7
q("N7","knowledge",1,"The document that is the borrower's promise to repay a loan is the:",
  ["Mortgage","Promissory note","Deed","Title policy"],1,
  "The note is the evidence of the debt; the mortgage secures it with the property.",GEN+OUTLINE_N+" VII.A")
q("N7","application",2,"A buyer offers $250,000 for a home that appraises at $240,000 and borrows $216,000. What is the loan-to-value ratio?",
  ["86.4%","90%","86%","94%"],1,
  "LTV uses the lesser of price or appraised value: $216,000 / $240,000 = 90%.",GEN+OUTLINE_N+" VII.A")
q("N7","application",2,"Under the Homeowners Protection Act, PMI on a conventional loan must automatically terminate when the loan balance is scheduled to reach what percent of the original value?",
  ["80%","78%","75%","70%"],1,
  "Automatic termination is at 78% of original value if the borrower is current; the borrower may request cancellation at 80%.",GEN+"12 U.S.C. \u00a7 4902")
q("N7","knowledge",1,"Who does FHA mortgage insurance protect?",
  ["The borrower","The lender","The seller","The appraiser"],1,
  "FHA insurance, paid for by the borrower through mortgage insurance premiums, protects the lender against default.",GEN+"12 U.S.C. \u00a7 1709")
q("N7","analysis",3,"Under ability-to-repay rules, a lender making a residential mortgage must:",
  ["Skip income checks for insured loans","Make a reasonable, good-faith determination that the borrower can repay","Only check credit scores","Verify the appraisal twice"],1,
  "Regulation Z requires a reasonable and good-faith determination of ability to repay based on verified information.",GEN+"12 CFR \u00a7 1026.43")
q("N7","application",2,"An ad for a home loan states the down payment amount. Under Regulation Z, this 'trigger term' means the ad must also disclose:",
  ["Nothing more","Other required terms such as the APR and repayment terms","The seller's name","The lender's profit"],1,
  "Stating certain terms, such as a down payment amount, triggers additional required disclosures.",GEN+"12 CFR \u00a7 1026.24(d)")
q("N7","knowledge",1,"A borrower refinancing a primary residence with a new lender generally has a right to rescind within:",
  ["24 hours","3 business days","7 days","30 days"],1,
  "The right of rescission lasts 3 business days; it does not apply to purchase-money loans.",GEN+"12 CFR \u00a7 1026.23")
q("N7","analysis",3,"In a level-payment, fully amortized loan, how does the split of each payment change over time?",
  ["More goes to principal and less to interest","More goes to interest","The split is constant","Principal stops after 10 years"],0,
  "Interest is charged on the declining balance, so the principal share of each payment grows.",GEN+OUTLINE_N+" VII.A")
q("N7","application",2,"A foreclosed Alabama owner-occupied home with a homestead exemption: within how long after the sale may the owner redeem?",
  ["30 days","180 days","1 year in all cases","3 years"],1,
  "For residential property with a homestead exemption claimed that tax year, redemption is within 180 days (never later than one year), versus one year for other property.","Ala. Code \u00a7 6-5-248(b), (h)")
# N8
q("N8","application",2,"The seller collected $1,500 rent for a 30-day month. The sale closes on the 11th and the buyer owns the day of closing. What is the credit to the buyer?",
  ["$500","$1,000","$1,050","$1,500"],1,
  "Buyer owns days 11-30 = 20 days; $1,500 / 30 x 20 = $1,000 credit to the buyer.","Math; proration method per Pearson VUE handbook math notes (question states 30-day month and who owns closing day)")
q("N8","application",2,"What is the first month's interest on a $200,000 loan at 6% annual interest?",
  ["$600","$1,000","$1,200","$12,000"],1,
  "$200,000 x 0.06 = $12,000 per year; / 12 = $1,000.","Math")
q("N8","analysis",3,"A property is worth $360,000 after a 20% increase in value. What was it worth before?",
  ["$288,000","$300,000","$320,000","$432,000"],1,
  "Original x 1.20 = $360,000, so original = $300,000.","Math")
q("N8","analysis",3,"A broker earned a $9,000 commission at 4.5%. What was the sale price?",
  ["$180,000","$200,000","$202,500","$405,000"],1,
  "$9,000 / 0.045 = $200,000.","Math")
# S10
q("S10","application",2,"A salesperson obtained her license by listing a false prior employer on the application. This is:",
  ["Not a violation if she passes the exam","A prohibited act: procuring a license by fraud, misrepresentation or a material misstatement",
   "A violation only if she is caught within a year","A matter only for the testing company"],1,
  "Procuring or attempting to procure a license by fraud, misrepresentation, deceit or material misstatement is prohibited.",L36+"(b)(1)")
q("S10","application",2,"A licensee sells his own home and lies about a known roof problem. Does license law apply?",
  ["No; it applies only to clients' property","Yes; dishonesty in selling property of his own, or of a spouse, child or parent, is a violation","Only if he uses the MLS","Only if the buyer is a client"],1,
  "Misrepresentation or dishonest acts in selling, buying, trading or renting the licensee's own property (or a spouse's, child's or parent's) are violations.",L36+"(b)(2)")
q("S10","application",2,"An agent tells a buyer, 'I guarantee this house will be worth 30 percent more in two years.' This is most clearly:",
  ["Permissible opinion","A false promise likely to induce a contract","A required disclosure","A net listing"],1,
  "Making false promises of a character likely to influence or induce a person to contract is prohibited.",L36+"(b)(4)")
q("S10","analysis",3,"An ad for a home says 'Rated #1 School District, no flood risk' when neither is true. Which standard applies?",
  ["Only the MLS rules","Advertising that deceives or tends to create a misleading impression is prohibited","Only fair housing","Ads are exempt if the owner approves"],1,
  "Publishing any advertisement that deceives or is likely to deceive, or tends to create a misleading impression, is a violation.",L36+"(b)(6)")
q("S10","application",2,"A licensee deposits a buyer's earnest money in his company operating account. Which violation is clearest?",
  ["Failing to account for, or commingling, money belonging to others","Net listing","Blind ad","Inducing breach"],0,
  "Commingling money belonging to others with the licensee's own funds is prohibited.",L36+"(b)(8)a")
q("S10","application",2,"After a buyer signs a purchase contract, the agent never gives the buyer a copy. This violates the duty to:",
  ["Give a copy of each listing, contract, lease and other document to each party executing it with reasonable promptness","Record the contract","Send it to the Commission","Notarize it"],0,
  "Failing to voluntarily furnish each party a copy of each document they sign with reasonable promptness is a violation.",L36+"(b)(10)")
q("S10","analysis",3,"A broker lets an unlicensed assistant negotiate price and write contract terms with buyers. Which provision is most directly violated?",
  ["Establishing an association with an unlicensed person expected or required to act as a licensee","Net listing","Blind advertising","Failing to display the sign"],0,
  "Associating with an unlicensed person who is expected or required to act as a licensee, or helping circumvent the chapter, is prohibited.",L36+"(b)(16)")
q("S10","analysis",3,"An agent and buyer sign a side letter showing a higher purchase price than the real price to help the buyer get a larger loan. This is:",
  ["Legal if the lender approves","Misrepresenting or failing to disclose to a lender the true terms of a sale","Permitted for investors","A violation only if the loan fails"],1,
  "Misrepresenting or failing to disclose to any lender or interested party the true terms of a sale is prohibited.",L36+"(b)(20)")
q("S10","knowledge",1,"Which is a ground for discipline under license law?",
  ["A guilty or nolo contendere plea to, or conviction of, a felony or a crime involving moral turpitude","A parking ticket","A late CE reminder","A lawful commission dispute"],0,
  "A plea of guilty or nolo contendere to, or a finding or conviction of, a felony or crime of moral turpitude is a listed ground.",L36+"(b)(22)a")
q("S10","application",2,"A court enters a final money judgment against a licensee for an act in his real estate business. Under license law this:",
  ["Has no effect","Is a ground for discipline","Cancels all listings","Applies only to brokers"],1,
  "A final money judgment resulting from an act or omission in the pursuit of the licensee's real estate business is a listed ground.",L36+"(b)(22)b")
q("S10","analysis",3,"A licensee carelessly leaves a required addendum out of a contract, causing the buyer a loss. Which provision best fits?",
  ["Acting negligently or incompetently in performing an act requiring a license","Net listing","Rebates","Blind advertising"],0,
  "Negligent or incompetent performance of licensed acts is a listed violation.",L36+"(b)(26)")
q("S10","application",2,"An AREC auditor demands the file for a closed transaction and the broker refuses. This is:",
  ["Allowed with a lawyer present","A violation: failing or refusing on demand to produce a document, book or record for the Commission","Allowed after 90 days","Allowed for closed files"],1,
  "Failing or refusing on demand to produce a record concerning a transaction for Commission inspection is prohibited.",L36+"(b)(27)")
q("S10","application",2,"A licensee under investigation ignores the Commission's written requests for information for months. This is:",
  ["Not a violation until a hearing","A violation: failing within a reasonable time to provide requested information","Permitted if a lawyer is hired","A violation only for brokers"],1,
  "Failing within a reasonable time to provide information requested during an investigation or after a formal complaint is a violation.",L36+"(b)(28)")
q("S10","application",2,"A seller demands the return of a signed document the licensee holds, and the licensee refuses without cause. This is:",
  ["Acceptable until closing","A violation: failing without cause to surrender, on demand, a document to its rightful owner","A fair housing violation","Only a civil matter"],1,
  "Failing without cause to surrender a document or instrument to the rightful owner on demand is prohibited.",L36+"(b)(29)")
q("S10","application",2,"A listing agreement says it renews automatically for another 90 days unless the seller cancels in writing. Under AREC rules:",
  ["That is a normal clause","Listing contracts shall contain no provision for automatic extensions","It is allowed if bolded","Only residential listings are covered"],1,
  "Rule 790-X-3-.05 prohibits automatic extension provisions in listing contracts.","Ala. Admin. Code r. 790-X-3-.05; Ala. Code \u00a7 34-27-36(b)(18)")
# S2
q("S2","application",2,"A broker licensed in Georgia moves to Alabama. To get a reciprocal broker license, besides the certificate of licensure, she must:",
  ["Take the full national exam again","Complete at least six hours of Commission-approved Alabama real estate coursework and pass the Alabama written exam","Complete a 60-hour prelicense course","Wait 24 months"],1,
  "Reciprocal applicants show six approved hours of Alabama coursework and pass the Commission's Alabama exam instead of the full exam.","Ala. Code \u00a7 34-27-32(c)(1); Pearson VUE AL Candidate Handbook #093300 (Reciprocal applicants)")
q("S2","analysis",3,"An applicant's real estate license was revoked in another state 18 months before applying in Alabama. Result?",
  ["Eligible","Not eligible unless more than two years have passed (and then only with the commissioners' approval)","Eligible after a fine","Eligible with a letter of reference"],1,
  "An applicant must not have been revoked in any state within two years; beyond two years, commissioner approval is required.","Ala. Code \u00a7 34-27-32(a)(3)")
q("S2","knowledge",1,"Before issuing a license, the Commission requires:",
  ["A character reference only","State and national criminal history background checks","A credit report","A bond"],1,
  "Both state and national criminal history checks, with fingerprints, are required.","Ala. Code \u00a7 34-27-32(m)")
# S4
q("S4","application",2,"A company keeps a sales office inside a condominium complex, staffed by licensees who show units; unlicensed staff only do clerical work. Is a branch office license needed?",
  ["Yes, always","No, if the stated conditions are met, including confining activity to that complex","Only for rentals","Only if there is a sign"],1,
  "An on-site condominium office is not a branch if licensed persons conduct licensed activity and activity is confined to that complex.","Ala. Admin. Code r. 790-X-2-.24")
q("S4","application",2,"A broker is qualifying broker for two companies at the same address. How many licenses must he hold?",
  ["One for both","A separate license for each firm he represents as qualifying broker","Only one with a letter","Three"],1,
  "A broker holds a separate license for each firm he represents as qualifying broker.","Ala. Admin. Code r. 790-X-2-.04(5); Ala. Code \u00a7 34-27-32(i)")
# S6
q("S6","application",2,"An office inspection is announced by AREC staff. The qualifying broker must make available records including:",
  ["Only closed files","Pending and closed transaction files, the RECAD office policy and recent trust account bank statements and reconciliations","Personal tax returns","Marketing plans"],1,
  "The rule lists the RECAD office policy, transaction files, trust account statements for the past six months, reconciliations and ledgers.","Ala. Admin. Code r. 790-X-3-.09")
q("S6","analysis",3,"The executive director issues a cease and desist order to an unlicensed person. When does the order become final?",
  ["Immediately","15 days after service, unless the accused requests a hearing","30 days","Only after court review"],1,
  "The order becomes final 15 days after service unless a hearing is requested.","Ala. Code \u00a7 34-27-36(d)(1)")
# S9
q("S9","analysis",3,"Two licensees at the same company are designated single agents for a buyer and a seller. Is the qualifying broker assumed to know the confidential information of both clients?",
  ["Yes","No; neither the qualifying broker, the designated agents nor other licensees are assumed to have knowledge of another party's information","Yes, if in the same office","Only the seller's"],1,
  "A designated single agent is not a dual agent, and no one in the company is assumed to know the other party's confidences.","Ala. Code \u00a7 34-27-82(g)")
q("S9","knowledge",1,"A transaction facilitator's duties to the parties are limited to those in which Alabama section?",
  ["34-27-31","34-27-84","34-27-36","34-27-8"],1,
  "When serving as a transaction facilitator, the licensee's duties are those listed in \u00a7 34-27-84.","Ala. Code \u00a7 34-27-82(f)")
q("S9","application",2,"A licensee receives a buyer's written offer. What does the law require about presenting it?",
  ["Present only the best offers","Present all written offers in a timely and truthful manner","Present only after 24 hours","Present only with the buyer's consent"],1,
  "When assisting in negotiation, licensees must present all written offers timely and truthfully.","Ala. Code \u00a7 34-27-84(a)(5)")
# S3
q("S3","knowledge",1,"How is an inactive license renewed?",
  ["It need not be renewed","In the same manner as an active license","By a letter to the broker","Only by reapplication"],1,
  "An inactive license must be renewed in the same manner as an active license.","Ala. Code \u00a7 34-27-35(i)")
# S8
q("S8","application",2,"A qualifying broker is replaced by a successor broker who will provide the owner's services. What must the first broker do with held trust funds?",
  ["Keep them","Provide a complete accounting and transfer the funds to the successor","Disburse to the owner in cash","Deposit with AREC"],1,
  "The first broker must give a complete accounting and transfer the funds to the successor broker.","Ala. Admin. Code r. 790-X-3-.03(4)")
q("S8","analysis",3,"A landlord ends a property management agreement. Within what time must the qualifying broker provide an accounting of security deposits and related trust funds to the landlord or new manager?",
  ["24 hours","7 business days of the termination effective date","30 days","90 days"],1,
  "The accounting, with payment of funds, is due within seven business days of the management termination effective date.","Ala. Admin. Code r. 790-X-3-.03(6)(c)")

# Deterministic choice shuffle (seeded by id) so the correct letter is spread evenly and stable between builds.
import random, hashlib
for x in Q:
    r = random.Random(int(hashlib.md5(x["id"].encode()).hexdigest(),16))
    correct = x["choices"][x["answer"]]
    r.shuffle(x["choices"]); x["answer"] = x["choices"].index(correct)

json.dump(T, open(os.path.join(ROOT,"data","topics.json"),"w"), indent=1, ensure_ascii=False)
json.dump(Q, open(os.path.join(ROOT,"data","questions.json"),"w"), indent=1, ensure_ascii=False)
from collections import Counter
c=Counter(x["topic"] for x in Q); print(len(Q), dict(c))
for x in Q: assert 0<=x["answer"]<4 and len(x["choices"])==4, x["id"]
