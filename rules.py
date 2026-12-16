# The playbook: each rule = regex + risk level + explanation + safer wording.
# Add more rules here to make the tool smarter.

RULES = [
    {
        "type": "Auto-renewal",
        "pattern": r"automatic(ally)?\s+renew|auto[- ]?renew|successive\s+terms?",
        "risk": "Medium",
        "why": "The contract renews by itself, so you can get locked in if you miss the cancellation window.",
        "suggestion": "Require written renewal consent, or add a notice period of at least 30 days before renewal.",
    },
    {
        "type": "Unlimited liability",
        "pattern": r"without\s+limit|unlimited\s+liability|liable\s+for\s+all\s+(damages|losses)|no\s+(limit|cap)\s+on\s+liability",
        "risk": "High",
        "why": "There is no cap on damages, so one dispute could cost far more than the contract is worth.",
        "suggestion": "Cap liability at the fees paid in the last 12 months and exclude indirect damages.",
    },
    {
        "type": "One-sided termination",
        "pattern": r"terminate[^.]{0,60}(at\s+any\s+time|sole\s+discretion)|sole\s+discretion[^.]{0,40}terminat",
        "risk": "High",
        "why": "One party can walk away whenever it wants while the other may be stuck.",
        "suggestion": "Make termination mutual, with written notice (e.g. 30 days) and a chance to fix a breach.",
    },
    {
        "type": "Non-compete",
        "pattern": r"non[- ]?compete|shall\s+not\s+(engage|compete)|not\s+to\s+compete",
        "risk": "Medium",
        "why": "It can stop you from working with other clients or in your field.",
        "suggestion": "Limit the duration, geography and scope, or remove the clause.",
    },
    {
        "type": "Indemnity",
        "pattern": r"indemnif|hold\s+harmless",
        "risk": "Medium",
        "why": "You may have to cover the other party's losses and legal costs.",
        "suggestion": "Make indemnity mutual and limited to third-party claims caused by your own breach.",
    },
    {
        "type": "Penalty / late fees",
        "pattern": r"late\s+fee|penalt(y|ies)|liquidated\s+damages|interest\s+at[^.]{0,30}per\s+(month|annum)",
        "risk": "Medium",
        "why": "Heavy fixed charges can apply even for small delays.",
        "suggestion": "Cap the late fee at a reasonable rate and add a grace period.",
    },
    {
        "type": "IP assignment",
        "pattern": r"assign(s|ed)?\b[^.]{0,60}(intellectual\s+property|work\s+product|all\s+rights)|work\s+made\s+for\s+hire",
        "risk": "High",
        "why": "You may give up ownership of what you create, including work done outside this project.",
        "suggestion": "Limit the assignment to deliverables for this project and keep your pre-existing IP.",
    },
    {
        "type": "Exclusivity",
        "pattern": r"exclusive(ly)?\b|exclusivity|sole\s+supplier",
        "risk": "Medium",
        "why": "You may be blocked from dealing with anyone else.",
        "suggestion": "Limit exclusivity by time and scope, or make it mutual.",
    },
    {
        "type": "Unilateral amendment",
        "pattern": r"(may|reserves\s+the\s+right\s+to)\s+(modify|amend|change|revise)[^.]{0,80}(at\s+any\s+time|without\s+(prior\s+)?notice|sole\s+discretion)",
        "risk": "High",
        "why": "One side can change the terms later without your agreement.",
        "suggestion": "Require changes to be in writing and signed by both parties.",
    },
    {
        "type": "Jurisdiction",
        "pattern": r"exclusive\s+jurisdiction|submit\s+to\s+the\s+jurisdiction|courts?\s+of\s+[A-Z]?[a-z]+\s+shall",
        "risk": "Medium",
        "why": "Disputes must be fought in a court that may be far away and costly for you.",
        "suggestion": "Pick a neutral or convenient location, or use arbitration.",
    },
    {
        "type": "Perpetual confidentiality",
        "pattern": r"confidential[^.]{0,100}(perpetual|indefinite|in\s+perpetuity)",
        "risk": "Medium",
        "why": "Secrecy duties that never end are hard to manage.",
        "suggestion": "Set a fixed period, e.g. 2 to 5 years after the contract ends.",
    },
    {
        "type": "Waiver of rights",
        "pattern": r"waives?\s+(all|any)\s+(rights?|claims?)",
        "risk": "High",
        "why": "You may lose legal remedies you would normally have.",
        "suggestion": "Remove the waiver or limit it to clearly defined situations.",
    },
    {
        "type": "Non-refundable payment",
        "pattern": r"non[- ]?refundable",
        "risk": "Medium",
        "why": "You may not get money back even if the service is not delivered.",
        "suggestion": "Allow refunds for non-delivery or for termination due to the other side's breach.",
    },
    {
        "type": "Warranty disclaimer",
        "pattern": r"as[- ]is\b|disclaims?\s+all\s+warrant",
        "risk": "Medium",
        "why": "The provider takes no responsibility for quality or fitness.",
        "suggestion": "Ask for basic warranties on performance and quality.",
    },
]

# Clauses a normal contract should have. If the regex is not found, it is reported as missing.
REQUIRED = {
    "Termination": r"terminat",
    "Governing law": r"governed\s+by|governing\s+law",
    "Confidentiality": r"confidential",
    "Limitation of liability": r"limitation\s+of\s+liability|liability[^.]{0,60}(shall\s+not\s+exceed|capped|limited\s+to)",
    "Payment terms": r"payment|invoice|fees",
    "Dispute resolution": r"arbitration|mediation|dispute",
}
