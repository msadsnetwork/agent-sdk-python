"""MSADS_KEY=... MSADS_AGENT_ID=agt_... MSADS_UNIT=msads_... python examples/quickstart.py  (test mode: nothing is billed)"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from msads_agent import AgentExchange, MsadsError

ax = AgentExchange(agent_id=os.environ["MSADS_AGENT_ID"], key=os.environ["MSADS_KEY"], secret=os.environ.get("MSADS_SIGNING_SECRET"))
try:
    res = ax.get_offers({"unit": os.environ["MSADS_UNIT"], "test": True, "max_offers": 2,
                         "intent": {"task_type": "purchase", "category": "electronics.laptops"},
                         "consent": {"user_consented_to_offers": True}})
    offers = res.get("offers", [])
    for o in offers:
        print(AgentExchange.sponsored_text(o), "\n")
    if offers:
        print(ax.send_event(offers[0]["offer_ref"], "impression", "imp-" + offers[0]["offer_ref"]))
except MsadsError as e:
    print("MS Ads error", e.status, e.body)
