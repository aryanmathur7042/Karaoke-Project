import time
import sys
import os
import re

try:
    import pygame
except ImportError:
    print("Error: 'pygame' library is not installed.")
    print("Please install it by running: pip install pygame")
    sys.exit(1)

def record_sync(audio_path, raw_lyrics_path):
    # Read the existing lyrics and remove the old fake timestamps
    lines = []
    if not os.path.exists(raw_lyrics_path):
        print(f"Error: {raw_lyrics_path} not found.")
        sys.exit(1)
        
    with open(raw_lyrics_path, 'r', encoding='utf-8') as f:
        for line in f:
            cleaned_line = re.sub(r"^\[\d{2}:\d{2}(?:\.\d+)?\]\s*", "", line).strip()
            if cleaned_line:
                lines.append(cleaned_line)

    if not os.path.exists(audio_path):
        print(f"Error: Audio file '{audio_path}' not found.")
        sys.exit(1)

    os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"
    pygame.mixer.init()
    pygame.mixer.music.load(audio_path)
    
    # Instructions
    print("\n" + "="*50)
    print("🎤 Interactive Sync Tool 🎤")
    print("Since the exact timing of the song is unknown, you can")
    print("record it yourself by listening and pressing a key!")
    print("\nInstructions:")
    print("  1. Press ENTER to start the music.")
    print("  2. When you hear the singer start a line, press ENTER again.")
    print("  3. The exact timestamp will be recorded automatically.")
    print("==================================================\n")
    
    input("Ready? Press ENTER to start the song...")
    pygame.mixer.music.play()
    
    synced_lyrics = []
    
    try:
        for line in lines:
            print(f"\n🔜 Next lyric: '{line}'")
            print("Press ENTER right when you hear it...", end='', flush=True)
            
            # Block until they press Enter
            sys.stdin.readline()
            
            # Capture the exact time
            pos_ms = pygame.mixer.music.get_pos()
            if pos_ms < 0: 
                pos_ms = 0
                
            minutes = pos_ms // 60000
            seconds = (pos_ms % 60000) / 1000.0
            
            stamp = f"[{minutes:02d}:{seconds:05.2f}]"
            synced_lyrics.append(f"{stamp} {line}")
            print(f"   ✅ Logged!  {stamp} {line}")
            
    except KeyboardInterrupt:
        print("\n\nSyncing stopped early.")
        
    print("\nStopping audio...")
    pygame.mixer.music.stop()
    pygame.mixer.quit()
    
    if synced_lyrics:
        print("\nWriting perfectly synced lyrics to 'bairan.txt'...")
        with open("bairan.txt", "w", encoding="utf-8") as f:
            for l in synced_lyrics:
                f.write(l + "\n")
        print("\nDone! Now run `python karaoke.py` to see your masterpiece.")
    else:
        print("No lines synced.")

if __name__ == "__main__":
    audio_file = "Bairan (PenduJatt.Com.Se).mp3"
    lyrics_file = "bairan.txt"
    record_sync(audio_file, lyrics_file)
