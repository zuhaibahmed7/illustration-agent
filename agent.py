import os
import uuid
from google.adk.agents import Agent
from google.genai import Client

client = Client()

BUCKET_NAME = os.getenv("GOOGLE_CLOUD_PROJECT") + "-images"

def generate_image(prompt: str) -> dict:
    """Generate a branded illustration for Cymbal Stadiums.
    
    Args:
        prompt: Text describing the image to generate
    Returns:
        dict with image_url of the generated image
    """
    full_prompt = f"""Create a Corporate Memphis style illustration with:
    - Color palette: purples and greens on sunset gradients
    - Style: flat vector illustration
    - Theme: stadium/sports and maintenance imagery
    - Content: {prompt}"""
    
    response = client.models.generate_content(
        model=os.getenv("IMAGE_MODEL", "gemini-2.5-flash-preview-04-17"),
        contents=full_prompt
    )
    
    from google.cloud import storage
    storage_client = storage.Client()
    bucket = storage_client.bucket(BUCKET_NAME)
    filename = f"images/{uuid.uuid4()}.png"
    blob = bucket.blob(filename)
    
    image_data = response.candidates[0].content.parts[0].inline_data.data
    blob.upload_from_string(image_data, content_type="image/png")
    
    url = f"https://storage.googleapis.com/{BUCKET_NAME}/{filename}"
    return {"image_url": url}

root_agent = Agent(
    model=os.getenv("MODEL", "gemini-2.5-flash"),
    name="illustration_agent",
    description="An agent designed to generate branded illustrations for Cymbal Stadiums.",
    instruction="""You are an illustration agent for Cymbal Stadiums.
    When given text, generate a branded illustration using Corporate Memphis style,
    purples and greens on sunset gradients, with stadium/sports and maintenance imagery.
    Use the generate_image tool to create the illustration.""",
    tools=[generate_image]
)
