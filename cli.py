import os
import argparse
from dotenv import load_dotenv
from core.llm_provider import MockLLM, GeminiLLM, GroqLLM, CohereLLM

from core.orchestrator import AIHungerGamesSystem

def main():
    load_dotenv()
    
    parser = argparse.ArgumentParser(description="AI-hunger-games System")
    parser.add_argument("--topic", type=str, required=True, help="The topic to discuss")
    parser.add_argument("--rounds", type=int, default=5, help="Max number of rounds")
    parser.add_argument("--mock", action="store_true", help="Force Mock LLM for demonstration")
    
    args = parser.parse_args()
    
    providers = []
    
    if args.mock:
        print("Running in MOCK MODE for demonstration.")
        providers = [MockLLM()]
    else:
        # Check for Groq (Load FIRST to be Judge)
        if os.getenv("GROQ_API_KEY"):
            try:
                providers.append(GroqLLM())
                print("Loaded: Groq LLM (Primary/Judge)")
            except Exception as e:
                print(f"Failed to load Groq: {e}")

        # Check for Gemini
        if os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY"):
            try:
                providers.append(GeminiLLM())
                print("Loaded: Gemini LLM")
            except Exception as e:
                print(f"Failed to load Gemini: {e}")

        # Check for Cohere
        if os.getenv("COHERE_API_KEY"):
            try:
                providers.append(CohereLLM())
                print("Loaded: Cohere LLM")
            except Exception as e:
                print(f"Failed to load Cohere: {e}")

        if not providers:
            print("No API Keys found (Gemini/Groq/Cohere). using Mock LLM.")
            providers = [MockLLM()]
    
    system = AIHungerGamesSystem(
        topic=args.topic,
        llm_providers=providers,
        max_rounds=args.rounds
    )
    
    system.run()

if __name__ == "__main__":
    main()
