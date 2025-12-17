import asyncio
import edge_tts

class TTSEngine:
    """
    A wrapper around edge-tts to generate Indian English speech.
    """
    def __init__(self, voice: str = "en-IN-NeerjaNeural", rate: str = "+0%", pitch: str = "+0Hz"):
        """
        Initialize the TTS engine.
        
        Args:
            voice (str): The voice model to use. Defaults to "en-IN-NeerjaNeural".
            rate (str): Speech rate adjustment (e.g., "+10%", "-5%").
            pitch (str): Pitch adjustment (e.g., "+2Hz", "-2Hz").
        """
        self.voice = voice
        self.rate = rate
        self.pitch = pitch

    async def synthesize(self, text: str, output_file: str) -> None:
        """
        Synthesize text to audio and save to a file.
        
        Args:
            text (str): The text to convert to speech.
            output_file (str): The path to save the output audio file.
        """
        communicate = edge_tts.Communicate(text, self.voice, rate=self.rate, pitch=self.pitch)
        await communicate.save(output_file)

    @staticmethod
    async def list_voices() -> None:
        """
        List all available voices filtering for Indian English.
        """
        voices = await edge_tts.list_voices()
        indian_voices = [v for v in voices if "en-IN" in v["ShortName"]]
        for v in indian_voices:
             print(f"- {v['ShortName']} ({v['Gender']})")

if __name__ == "__main__":
    # Quick test if run directly
    async def main():
        print("Available Indian English Voices:")
        await TTSEngine.list_voices()
    
    asyncio.run(main())
