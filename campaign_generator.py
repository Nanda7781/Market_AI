from groq_service import call_groq
from rag.vector_store import retrieve_context

def generate_campaign(product, audience, platform):

    user_query = f"{product} for {audience} on {platform}"

    # Retrieve relevant knowledge
    context = retrieve_context(user_query)

    prompt = f"""
    You are an expert marketing strategist.

    Use the following retrieved marketing insights:

    {context}

    Now create a professional marketing campaign for:

    Product: {product}
    Target Audience: {audience}
    Platform: {platform}

    Include:
    - Campaign Objective
    - Messaging Strategy
    - 3 Content Ideas
    - 2 Ad Copies
    - KPIs

    Avoid markdown symbols.
    """

    return call_groq(prompt)
