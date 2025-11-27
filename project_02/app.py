import os
import time
import sh_tts_edge as tts

SLEEP_SECONDS: float = 1


def fix_text(text: str | None) -> str | None:
    """
    Fix text function.
    """

    if not text:
        return None

    text = text.strip()

    if not text:
        return None

    while "  " in text:
        text = text.replace("  ", " ")

    return text

def fix_text_for_speech(text: str) -> str:
    """
    Fix text for speech
    """

    text = text.replace("‌", " ")

    text = text.replace("سیاره", "سَیّاره")

    return text


def main() -> None:
    """
    Main function.
    """

    os.system(command="cls" if os.name == "nt" else "clear")

    text_file_path: str = "./text.txt"

    if not os.path.exists(path=text_file_path):
        print(f"[-] File '{text_file_path}' not found!")
        exit()

    if not os.path.isfile(path=text_file_path):
        print(f"[-] File '{text_file_path}' not found!")
        exit()

    with open(file=text_file_path, mode="rt", encoding="utf-8") as file:
        text: str = file.read()

    original_paragraphs: list[str] = text.split(sep="\n")

    # print("=" * 50)
    # print("Original Paragraphs:")
    # for paragraph in original_paragraphs:
    #     print("-" * 50)
    #     print(paragraph)
    # print("=" * 50)
    # exit()

    fixed_paragraphs: list[str] = []
    for paragraph in original_paragraphs:
        paragraph = fix_text(text=paragraph)
        if paragraph:
            fixed_paragraphs.append(paragraph)

    # print("=" * 50)
    # print("Fixed Paragraphs:")
    # for paragraph in fixed_paragraphs:
    #     print("-" * 50)
    #     print(paragraph)
    # print("=" * 50)
    # exit()


    start_human_index: int = 1
    # start_human_index: int = 3 #  شماره پاراگرافی که به مشکل خورده است
    # finish_human_index: int = 3
    finish_human_index: int = len(fixed_paragraphs)

    print("=" * 50)
    print(
        f"Starting from {start_human_index} to {finish_human_index}: {finish_human_index - start_human_index + 1}"
    )
    for index in range(start_human_index - 1, finish_human_index):
        paragraph = fixed_paragraphs[index]
        paragraph = fix_text_for_speech(text=paragraph)

        print("-" * 50)
        print(f"[{index + 1}]")
        print(paragraph)

        new_index: str = str(index + 1).rjust(4, "0")
        audio_file_path: str = f"./mp3/audio_{new_index}.mp3"

        result: bool = tts.convert_text_to_speech(
            rate="-5%",
            pitch="+40Hz",
            volume="+20%",
            text=paragraph,
            voice=tts.VOICES_FEMALE[0],
            audio_file_path=audio_file_path,
        )

        if not result:
            print(f"[-] Stoped in index: {index + 1}!")
            exit()

        time.sleep(SLEEP_SECONDS)

    print("=" * 50)

    print("Finished.")
    print()


if __name__ == "__main__":
    main()
