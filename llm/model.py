import json
import os

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI


CATEGORIES = [
    "Battery Issues",
    "Firmware Issues",
    "Connectivity Issues",
    "Display Problems",
    "Audio Problems",
    "Login Problems",
    "Performance Problems",
]

PRODUCTS = ["Smart TV", "Headphones", "Camera", "Gaming Device"]


def get_llm():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return None

    return ChatOpenAI(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        temperature=0.2,
        base_url=os.getenv("OPENAI_BASE_URL"),
        api_key=api_key,
    )


def categorize_ticket(ticket: str) -> dict:
    llm = get_llm()
    if llm is None:
        return categorize_with_rules(ticket)

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "Classify the support ticket. Return only JSON with keys category and product. "
                f"Valid categories: {CATEGORIES}. Valid products: {PRODUCTS}.",
            ),
            ("human", "{ticket}"),
        ]
    )
    response = (prompt | llm).invoke({"ticket": ticket})
    try:
        result = json.loads(response.content)
        return {
            "category": result.get("category", "Performance Problems"),
            "product": result.get("product", "Gaming Device"),
        }
    except json.JSONDecodeError:
        return categorize_with_rules(ticket)


def generate_ticket_insights(ticket: str, category: str, product: str, similar_tickets: list[dict]) -> dict:
    llm = get_llm()
    if llm is None:
        return generate_insights_with_rules(ticket, category, product, similar_tickets)

    similar_text = "\n".join(
        f"- {item['ticket']} | Resolution: {item.get('resolution', 'Not available')}"
        for item in similar_tickets
    )
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a support AI assistant. Return only JSON with keys root_cause, "
                "recommendation, and executive_summary. Keep the answer practical and concise.",
            ),
            (
                "human",
                "Ticket: {ticket}\nCategory: {category}\nProduct: {product}\n"
                "Similar historical tickets:\n{similar_tickets}",
            ),
        ]
    )
    response = (prompt | llm).invoke(
        {
            "ticket": ticket,
            "category": category,
            "product": product,
            "similar_tickets": similar_text,
        }
    )
    try:
        return json.loads(response.content)
    except json.JSONDecodeError:
        return generate_insights_with_rules(ticket, category, product, similar_tickets)


def categorize_with_rules(ticket: str) -> dict:
    text = ticket.lower()
    product = "Gaming Device"
    if any(word in text for word in ["tv", "screen", "display", "hdmi", "remote"]):
        product = "Smart TV"
    elif any(word in text for word in ["headphone", "earbud", "bluetooth", "noise", "audio"]):
        product = "Headphones"
    elif any(word in text for word in ["camera", "lens", "photo", "video", "memory card"]):
        product = "Camera"
    elif any(word in text for word in ["console", "controller", "game", "login", "download"]):
        product = "Gaming Device"

    if any(word in text for word in ["battery", "charge", "charging", "drain", "power"]):
        category = "Battery Issues"
    elif any(word in text for word in ["firmware", "update", "version", "patch"]):
        category = "Firmware Issues"
    elif any(word in text for word in ["wifi", "bluetooth", "pair", "connect", "network"]):
        category = "Connectivity Issues"
    elif any(word in text for word in ["screen", "display", "flicker", "black", "pixel"]):
        category = "Display Problems"
    elif any(word in text for word in ["sound", "audio", "speaker", "volume", "noise"]):
        category = "Audio Problems"
    elif any(word in text for word in ["login", "account", "password", "sign in"]):
        category = "Login Problems"
    else:
        category = "Performance Problems"

    return {"category": category, "product": product}


def generate_insights_with_rules(ticket: str, category: str, product: str, similar_tickets: list[dict]) -> dict:
    playbooks = {
        "Battery Issues": {
            "root_cause": (
                "The ticket points to abnormal power consumption rather than a simple usage question. "
                "Likely causes include a recent firmware change affecting battery optimization, a background "
                "process that is preventing sleep mode, battery calibration drift, or wireless features keeping "
                "the device active longer than expected."
            ),
            "recommendation": (
                "Ask the customer for firmware version, device age, charging pattern, and when the drain started. "
                "Have them restart the device, fully charge it, disable unused wireless features, and review battery "
                "usage if available. If the issue began after an update, confirm the latest patch is installed and "
                "escalate to product engineering if multiple recent tickets show the same firmware version."
            ),
            "risk": "Monitor as a potential firmware regression if similar tickets cluster after the same update.",
        },
        "Firmware Issues": {
            "root_cause": (
                "The issue is most consistent with firmware installation failure, version mismatch, or a compatibility "
                "problem introduced by a recent software release. The device may be stuck between versions, using a "
                "corrupted update package, or failing validation because of unstable network or power conditions."
            ),
            "recommendation": (
                "Confirm the current firmware version, target version, update method, power state, and network quality. "
                "Retry the update on a stable connection, keep the device powered during installation, and perform a "
                "settings reset only after preserving customer preferences. Escalate if the same build appears in "
                "several failures or if the device cannot exit the update screen."
            ),
            "risk": "Treat repeated failures on the same build as a release-quality signal.",
        },
        "Connectivity Issues": {
            "root_cause": (
                "The symptoms suggest connection instability caused by pairing state, network compatibility, weak signal, "
                "router configuration, Bluetooth profile negotiation, or a device waking from standby without restoring "
                "its previous connection cleanly."
            ),
            "recommendation": (
                "Collect router or source-device model, connection type, distance, error messages, and whether the issue "
                "started after an update. Ask the customer to forget and re-pair the device, restart the router or source, "
                "test another network, and update firmware. Escalate when similar tickets mention the same router, phone OS, "
                "Bluetooth version, or standby behavior."
            ),
            "risk": "Watch for clusters tied to a specific router model, phone OS, or Bluetooth chipset.",
        },
        "Display Problems": {
            "root_cause": (
                "The ticket indicates a visual output problem that may come from picture settings, panel refresh behavior, "
                "HDMI handshake failure, cable quality, source-device compatibility, or a firmware change affecting display "
                "processing."
            ),
            "recommendation": (
                "Ask for input source, cable type, picture mode, firmware version, and whether audio continues when the "
                "screen fails. Have the customer restart the device, test another HDMI cable or input, reset picture settings, "
                "disable motion or enhancement settings, and install available updates. Escalate if the issue appears across "
                "multiple inputs or similar tickets mention the same panel behavior."
            ),
            "risk": "Prioritize escalation if display failures occur across inputs or after a common firmware update.",
        },
        "Audio Problems": {
            "root_cause": (
                "The issue likely involves audio routing, codec negotiation, speaker calibration, microphone processing, "
                "source-device compatibility, or a firmware change affecting volume, delay, or channel balance."
            ),
            "recommendation": (
                "Capture source device, connection type, app, codec if available, firmware version, and whether the issue "
                "happens across multiple sources. Ask the customer to reconnect the device, reset audio settings, test another "
                "source, check balance and volume limits, and update firmware. Escalate if multiple cases mention the same "
                "codec, app, or firmware version."
            ),
            "risk": "Monitor for codec-specific or app-specific clusters that may require engineering validation.",
        },
        "Login Problems": {
            "root_cause": (
                "The ticket suggests an authentication or account synchronization problem. Likely causes include expired "
                "tokens, password mismatch, cached credentials, two-factor validation failure, subscription entitlement "
                "sync delay, or a service-side account issue."
            ),
            "recommendation": (
                "Verify account status, region, subscription entitlement, recent password changes, and service availability. "
                "Ask the customer to reset the password, clear app cache, restart the device, retry two-factor authentication, "
                "and test login on another device. Escalate to account support if entitlement or token issues persist after "
                "credential reset."
            ),
            "risk": "Escalate quickly when many customers report login failures at the same time.",
        },
        "Performance Problems": {
            "root_cause": (
                "The symptoms point to degraded device performance caused by background processing, storage pressure, app "
                "cache growth, thermal throttling, corrupted settings, or a recent update increasing resource usage."
            ),
            "recommendation": (
                "Collect firmware version, free storage, recent app installs, uptime, and when slowdowns started. Ask the "
                "customer to restart the device, remove unused apps or files, close background apps, install updates, and "
                "reset settings if the issue continues. Escalate if several tickets show performance degradation after the "
                "same update or on the same product model."
            ),
            "risk": "Use similar tickets to separate isolated device maintenance from a broader software regression.",
        },
    }
    playbook = playbooks.get(category, playbooks["Performance Problems"])
    evidence = summarize_retrieval_evidence(similar_tickets)
    similar_count = len(similar_tickets)
    return {
        "root_cause": f"{playbook['root_cause']} {evidence}",
        "recommendation": playbook["recommendation"],
        "executive_summary": (
            f"This is classified as {category} for {product}. "
            f"The offline rules engine found {similar_count} similar historical ticket(s) and generated a support-ready "
            f"analysis using category playbooks plus retrieval evidence. Recommended next action: validate the customer's "
            f"device version and environment, follow the troubleshooting path, and escalate if repeat cases share the same "
            f"product model, firmware version, or trigger condition. Business signal: {playbook['risk']}"
        ),
    }


def summarize_retrieval_evidence(similar_tickets: list[dict]) -> str:
    if not similar_tickets:
        return (
            "No similar historical tickets were available, so confidence should be treated as moderate and the agent "
            "should collect more device details before escalation."
        )

    products = sorted({ticket.get("product", "Unknown product") for ticket in similar_tickets})
    categories = sorted({ticket.get("category", "Unknown category") for ticket in similar_tickets})
    best_score = max(ticket.get("similarity_score", 0) for ticket in similar_tickets)

    return (
        f"Retrieval evidence: similar cases are mainly in {', '.join(categories)} for {', '.join(products)}, "
        f"with a top similarity score of {best_score}. This supports using prior resolutions as the first response path."
    )
