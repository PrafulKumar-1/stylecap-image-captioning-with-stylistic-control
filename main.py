import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, VisionEncoderDecoderModel, ViTImageProcessor
from PIL import Image
import random

# Define a simple style dictionary
style_templates = {
    "formal": "The image depicts {}.",
    "humorous": "Looks like we have {} here!",
    "concise": "Image: {}.",
    "descriptive": "A captivating image showcasing {}."
}

# Synthetic image feature data (replace with actual image processing later)
# For now, we'll just use a list of possible image descriptions
image_features = [
    "a cat sleeping on a couch",
    "a sunny beach with palm trees",
    "a bustling city street at night",
    "a plate of delicious-looking pasta",
    "a snow-capped mountain range"
]

def generate_caption(image_description, style="formal"):
    """Generates a caption for an image based on the specified style."""
    template = style_templates.get(style, style_templates["formal"])  # Default to formal if style not found
    return template.format(image_description)

def main():
    """Main function to demonstrate image captioning with style control."""

    # Select a random image description from our synthetic data
    image_description = random.choice(image_features)

    # Generate captions with different styles
    formal_caption = generate_caption(image_description, style="formal")
    humorous_caption = generate_caption(image_description, style="humorous")
    concise_caption = generate_caption(image_description, style="concise")
    descriptive_caption = generate_caption(image_description, style="descriptive")

    # Print the generated captions
    print("Image Description:", image_description)
    print("Formal Caption:", formal_caption)
    print("Humorous Caption:", humorous_caption)
    print("Concise Caption:", concise_caption)
    print("Descriptive Caption:", descriptive_caption)

if __name__ == "__main__":
    main()