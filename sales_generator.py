from groq_service import call_groq

def generate_sales_pitch(product, audience):

    prompt = f"""
    Create a persuasive and intelligent sales pitch for:

    Product: {product}
    Audience: {audience}

    Include:
    - Identified Problem
    - Proposed Solution
    - Key Benefits
    - Competitive Advantage
    - Emotional Trigger
    - Strong Closing Statement
    """

    return call_groq(prompt)
