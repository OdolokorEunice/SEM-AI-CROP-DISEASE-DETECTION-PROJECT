import os
from openai import AzureOpenAI

from dotenv import load_dotenv

# Load environment variables
load_dotenv()


endpoint = os.getenv("ENDPOINT")
model_name = os.getenv("MODEL_NAME")
deployment = os.getenv("DEPLOYMENT")

API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
api_version = "2024-12-01-preview"

client = AzureOpenAI(
    azure_endpoint=endpoint,
    azure_deployment=deployment,
    api_version=api_version,
    api_key=API_KEY, 
)

# === Define the function schema the model will call when all fields are collected ===
functions = [
    {
        "name": "collect_features",
        "description": "Collects all features needed for the crop prediction model.",
        "parameters": {
            "type": "object",
            "properties": {
                "Region": {
                    "type": "string",
                    "description": "Geographic region (e.g., West, East, North, South)."
                },
                "Soil_Type": {
                    "type": "string",
                    "description": "Soil type (e.g., (Clay, Sandy, Loam, Silt, Peaty, Chalky)."
                },
                "Crop": {"type": "string", "description": "Crop name, e.g., Wheat, Rice, Maize, Barley, Soybean, Cotton"},
                "Rainfall_mm": {"type": "number", "description": "Total rainfall in mm"},
                "Temperature_Celsius": {"type": "number", "description": "Average temperature in Celsius"},
                "Fertilizer_Used": {"type": "boolean", "description": "Whether fertilizer was used, e.g True or False"},
                "Irrigation_Used": {"type": "boolean", "description": "Whether irrigation was used, e.g True or False"},
                "Weather_Condition": {"type": "string", "description": "Short description, e.g., Sunny, Rainy, Cloudy"},
                "Days_to_Harvest": {"type": "integer", "description": "Estimated days to harvest"}
            },
            # Mark all fields required so the model will follow-up until provided
            "required": [
                "Region", "Soil_Type", "Crop", "Rainfall_mm",
                "Temperature_Celsius", "Fertilizer_Used", "Irrigation_Used",
                "Weather_Condition", "Days_to_Harvest"
            ]
        }
    }
]
# === System prompt instructing the assistant to gather missing fields conversationally ===
system_prompt = (
    "You are a friendly assistant that collects agricultural variables. "
    "Ask the user natural, short follow-up questions for any missing fields.\n"
    "When you have every required field, call the function 'submit_soil_data' with all values typed correctly "
    "(numbers as numbers, booleans as true/false). If a value is ambiguous, ask a clarifying question."
)

# Start conversation history
messages = [
        {"role": "system", "content": (
            "You are an assistant that collects data for a crop prediction model. "
            "Ask the user simple, polite follow-up questions to obtain any missing fields "
            "so that the function 'collect_features' can be called with complete values."
        )},
        {"role": "user", "content": (
            "Hi — I want to predict crop outcomes. Please ask me the information you need."
        )}
    ]

