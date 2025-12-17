import asyncio
import textwrap
from tts_engine import TTSEngine

# Sample manifestation text if none is provided via other means
DEFAULT_MANIFESTATION_TEXT = """
Ananya, as you wake up to the golden rays of the sun, remember that you are a child of Magha, the second padam of your Nakshatra, an embodiment of leadership and creativity. The cosmos smiles upon you, celebrating your birth at the auspicious hour of 06:45 AM in the culturally rich city of Chennai. Your Lagna, Leo, mirrors your radiant aura and your spirited confidence, ready to take on the world. Remember your past accomplishments, for they are the foundation of your present. Your securing a campus placement in a top IT company was no ordinary feat. It was a testament to your determination, your resilience, and your unwavering will. Remember the pride in your heart, the joy in your eyes, that moment of triumph. Hold onto that energy, Ananya. It's the fire that fuels your journey. Embrace the lessons from your recent internship in AI/ML. The hours of dedication, the patience it took to learn, grown and excel, all of it has added another layer to your strengths. Your strong communication skills, your creativity, they have all been sharpened, honed, and magnified. You're growing, evolving, transforming into the person you're meant to be. Now, look toward the horizon, Ananya. Your future is a canvas waiting for your brushstrokes. Your goal to get promoted, to build strong technical expertise, it is within your reach. Your Leo Lagna roars with ambition, lighting up your path to success. But remember, your journey is not just about career growth. It's about balance, about achieving financial independence while maintaining a harmonious personal life. You're not just chasing success, Ananya. You're crafting a life of fulfillment and contentment. Repeat this to yourself: \"I am confident. I am capable. I am abundant in all aspects of my life.\" Let these words become your mantra. Your Nakshatra, Magha, endows you with the power to manifest your deepest desires. All you need is to believe in your potential, and the universe will conspire to make it happen. Harness the power of your strengths. Your leadership, your creativity, your confidence. They are your allies, your weapons, your guiding light. And as for your areas of improvement, remember, they are not weaknesses, but opportunities for growth. Impatience is just passion waiting for discipline. Overthinking is just intelligence waiting for direction. And delegating tasks is just leadership waiting for trust. You have it all within you, Ananya. Visualize your life goals. Picture yourself achieving financial independence, living a balanced life, inspiring and empowering others. See yourself being remembered as a beacon of hope, a source of strength. This is your legacy, Ananya. This is what you're destined for. Finally, take a deep breath and close your eyes. Picture yourself manifesting career growth, confidence, abundance, and inner peace. Feel the energy of your Nakshatra, resonate with the power of your Lagna. You are the universe in motion, Ananya. You are the creator of your destiny. You are unstoppable.
"""

async def main():
    # Configuration
    voice = "en-IN-NeerjaNeural" # Female, warm
    # voice = "en-IN-PrabhatNeural" # Male, also good
    
    output_file = "manifestation_audio.mp3"
    
    # Text to synthesize (trimming whitespace)
    text = textwrap.dedent(DEFAULT_MANIFESTATION_TEXT).strip()
    
    print(f"Synthesizing text with voice: {voice}...")
    print("-" * 30)
    print(text)
    print("-" * 30)

    # Initialize Engine
    tts = TTSEngine(voice=voice)
    
    # Run Synthesis
    try:
        await tts.synthesize(text, output_file)
        print(f"\n✅ Audio saved successfully to: {output_file}")
    except Exception as e:
        print(f"\n❌ Error during synthesis: {e}")

if __name__ == "__main__":
    asyncio.run(main())
