"""
DT TTS Edge Module - Version: 2.0
"""

from edge_tts import Communicate

RATE: str = "+0%"
PITCH: str = "+0Hz"
VOLUME: str = "+0%"

VOICES_MALE: list[str] = [
    "fa-IR-FaridNeural",
]

VOICES_FEMALE: list[str] = [
    "fa-IR-DilaraNeural",
]


def convert_text_to_speech(
    text: str,
    voice: str,
    audio_file_path: str,
    rate: str = RATE,
    pitch: str = PITCH,
    volume: str = VOLUME,
) -> bool:
    """
    Convert text to speech (Sync) function.
    """

    try:
        communicate = Communicate(
            text=text,
            rate=rate,
            pitch=pitch,
            voice=voice,
            volume=volume,
        )

        communicate.save_sync(
            audio_fname=audio_file_path,
        )

        return True

    except Exception as error:
        print(f"[-] Error: {error}")
        return False


async def convert_text_to_speech_async(
    text: str,
    voice: str,
    audio_file_path: str,
    rate: str = RATE,
    pitch: str = PITCH,
    volume: str = VOLUME,
) -> bool:
    """
    Convert text to speech (Async)
    """

    try:
        communicate = Communicate(
            text=text,
            rate=rate,
            pitch=pitch,
            voice=voice,
            volume=volume,
        )

        await communicate.save(
            audio_fname=audio_file_path,
        )

        return True

    except Exception as error:
        print(f"[-] Error: {error}")
        return False


if __name__ == "__main__":
    print("[-] This module is not meant to be run directly!")
