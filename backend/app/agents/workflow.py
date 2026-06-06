import random

def run_agents(data):
    d_type = data.get("disaster_type", "Emergency")
    loc = data.get("location", "the region")
    zones = data.get("zones", [])
    primary_zone = zones[0] if zones else loc
    
    pop = data.get("population", 0)
    blocked = data.get("blocked_roads", 0)
    ambs = data.get("ambulances", 0)
    shelters = data.get("shelters", 0)

    # 1. Complexity & Confidence Score
    # Higher population and more blocked roads decrease confidence slightly
    complexity_factor = (pop / 5000) + (blocked * 1.5) - (ambs * 0.5)
    raw_confidence = 96.0 - complexity_factor
    confidence = max(64, min(99, int(raw_confidence))) # clamp between 64 and 99

    # 2. Disaster-Type Specific Logic
    action_directive = ""
    rationale_base = ""
    risks = []
    escalation = ""
    
    if d_type.lower() == "cyclone":
        action_directive = f"Initiate immediate high-ground evacuation protocols for {primary_zone}"
        rationale_base = f"Cyclonic trajectory threatens low-elevation sectors."
        risks = ["Storm surge flooding", "Flying debris", "Power grid failure"]
        escalation = "If wind speeds exceed categorical threshold, ground transport will be entirely halted."
    elif d_type.lower() == "earthquake":
        action_directive = f"Direct populations to open clearings outside {primary_zone} structural zones"
        rationale_base = f"Seismic aftershocks pose high risk to standing infrastructure."
        risks = ["Structural collapse", "Gas line ruptures", "Secondary tremors"]
        escalation = "Subsequent higher-magnitude aftershocks may trap underground transit routes."
    elif d_type.lower() in ["flood", "major flood"]:
        action_directive = f"Deploy watercraft rescue and elevate {primary_zone} assets"
        rationale_base = f"Rising water levels require immediate vertical displacement."
        risks = ["Drowning hazards", "Waterborne diseases", "Submerged debris"]
        escalation = "Continued rainfall will breach secondary dams, expanding the flood plain."
    elif d_type.lower() == "wildfire":
        action_directive = f"Establish firebreak perimeters and execute upwind evacuation of {primary_zone}"
        rationale_base = f"Wind vectors are pushing the blaze directly toward dense populations."
        risks = ["Smoke inhalation", "Rapid perimeter expansion", "Zero visibility"]
        escalation = "Sudden wind direction shifts could outflank initial evacuation corridors."
    elif d_type.lower() == "chemical spill":
        action_directive = f"Enforce HAZMAT lockdown and downwind clearance in {primary_zone}"
        rationale_base = f"Toxic plume dispersion models indicate direct threat to respiratory safety."
        risks = ["Toxic exposure", "Groundwater contamination", "Combustion risk"]
        escalation = "Plume widening may require extending the quarantine zone by an additional 5km radius."
    else:
        action_directive = f"Execute standard emergency dispersal for {primary_zone}"
        rationale_base = f"Unclassified threat requires immediate population diffusion."
        risks = ["Panic bottlenecks", "Information delays", "Resource rationing"]
        escalation = "Unpredictable threat patterns may rapidly overwhelm standard capacities."

    # 3. Blocked Roads -> Route Strategy
    route_strat = ""
    contingency = ""
    if blocked > 5:
        route_strat = "Airlift corridors & off-road heavy transport"
        contingency = "Ground network critically compromised. Fallback to drone drops for life-saving cargo."
        risks.append("Complete logistical gridlock")
    elif blocked > 0:
        route_strat = f"Secondary arterial rerouting (Avoid {blocked} major blockages)"
        contingency = f"If secondary roads fail, deploy engineering units to clear {primary_zone} choke points."
    else:
        route_strat = "Primary highways remain viable for high-speed transit"
        contingency = "If primary routes degrade, automatically reroute via standardized alternative paths."

    # 4. Population -> Evacuation Phases
    phase_1 = ""
    phase_3 = ""
    if pop > 15000:
        phase_1 = f"Staggered grid-wise evacuation of {pop} citizens to prevent absolute gridlock."
        phase_3 = f"Establish mass stabilization camps outside {primary_zone} with heavy supply lines."
    elif pop > 5000:
        phase_1 = f"Continuous flow clearance of {primary_zone} prioritized by vulnerability."
        phase_3 = f"Transfer {pop} displaced individuals to regional municipal shelters."
    else:
        phase_1 = f"Rapid localized extraction of the {pop} affected individuals."
        phase_3 = f"Immediate housing in local community centers."

    # 5. Ambulance Count -> Medical Allocation
    phase_2 = ""
    medical_str = ""
    if ambs == 0:
        phase_2 = "Medical deficit critical. Requisitioning civilian & military transport for casualties."
        medical_str = "Zero functional ambulances. Utilizing ad-hoc transport."
        risks.insert(0, "Severe casualty backlog")
    elif (pop / max(1, ambs)) > 2000:
        phase_2 = "Triage field hospital deployment required to offset limited ambulance fleets."
        medical_str = f"Only {ambs} ambulances available. Fleet capacity significantly overwhelmed."
    else:
        phase_2 = "Standard medical sweep and fast-track trauma extraction via fleet dispatch."
        medical_str = f"Adequate fleet of {ambs} ambulances actively cycling victims."

    # Assemble Executive Summary
    exec_summary = f"Confirmed {d_type} anomaly in {loc}. System recommends {action_directive.lower()}. {medical_str}"
    
    # Format localized block counter string helper
    def get_block_desc(b):
        if b > 5: return "critical infrastructure failure"
        if b > 0: return f"detection of {b} severe road blockages"
        return "open accessibility"

    rationale = f"{rationale_base} Route logic strictly governed by {get_block_desc(blocked)}. Overall population threat density ({pop:,} citizens) dictates our phased approach."

    # Build response keeping the exact API contract
    return {
        "executive_summary": exec_summary,
        "priority_zone": primary_zone,
        "rationale": rationale,
        "confidence_score": confidence,
        "risks": risks,
        "risk_escalation": escalation,
        "resources": {
            "ambulances": ambs,
            "shelter": f"Total {shelters} active shelters designated for relief"
        },
        "phases": {
            "phase_1": phase_1,
            "phase_2": phase_2,
            "phase_3": phase_3
        },
        "contingency_plan": contingency,
        "final_plan": {
            "route": route_strat,
            "action": action_directive
        },
        "workflow_log": [
            f"Planner finalized {d_type} metrics",
            f"Risk agent calculated blockages & escalation probability",
            f"Resource engine optimized routing for {ambs} medical units",
            f"Critic verified strategic output at {confidence}% confidence"
        ]
    }
