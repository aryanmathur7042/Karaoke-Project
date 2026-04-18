import time
import sys
import os
import shutil

if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"

try:
    import pygame
except ImportError:
    print("Error: 'pygame' library is not installed.")
    sys.exit(1)

def parse_lrc(file):
    lyrics = []
    with open(file, "r", encoding="utf-8") as f:
        for line in f:
            if "]" not in line:
                continue
            time_part = line.split("]")[0][1:]
            text = line.split("]")[1].strip()
            
            minutes_str, seconds_str = time_part.split(":")
            total_time = int(minutes_str) * 60 + float(seconds_str)
            lyrics.append((total_time, text))
    return lyrics

def clear_screen():
    # Clears the terminal output for a clean UI
    os.system('cls' if os.name == 'nt' else 'clear')

def draw_ui(previous_lyric, current_lyric, upcoming_lyrics):
    clear_screen()
    
    # Dynamically detect terminal width so it's always centered perfectly
    term_width = shutil.get_terminal_size().columns
    w = term_width if term_width > 50 else 80

    # ANSI escape codes for beautiful colors
    RESET = "\033[0m"
    BOLD = "\033[1m"
    CYAN = "\033[96m"
    YELLOW = "\033[93m"
    DARK_GRAY = "\033[90m"
    MAGENTA = "\033[95m"
    
    # Push UI vertically toward the center of the screen
    print("\n" * 3)
    
    # Header
    print(f"{MAGENTA}{BOLD}{'='*w}{RESET}")
    print(f"{YELLOW}{BOLD}{'✨ BAIRAN - KARAOKE PLAYER ✨'.center(w)}{RESET}")
    print(f"{MAGENTA}{BOLD}{'='*w}{RESET}\n\n\n")
    
    # Previous line (fading away)
    if previous_lyric:
        print(f"{DARK_GRAY}{previous_lyric.center(w)}{RESET}\n\n")
    else:
        print("\n\n")
        
    # Current Line (Highlighted & Popping!)
    if current_lyric:
        highlight = f" 🎤   {current_lyric.upper()}   🎤 "
        print(f"{CYAN}{BOLD}{highlight.center(w)}{RESET}\n\n")
    
    # Upcoming lines (previewing next words)
    if upcoming_lyrics:
        print(f"{DARK_GRAY}{upcoming_lyrics[0].center(w)}{RESET}\n")
        if len(upcoming_lyrics) > 1:
            print(f"{DARK_GRAY}{upcoming_lyrics[1].center(w)}{RESET}\n")
            
    # Push footer down
    print("\n" * 3)
    print(f"{DARK_GRAY}{'Press Ctrl+C to Stop'.center(w)}{RESET}", flush=True)

def play_lyrics(audio_file, lyrics_file):
    # Enable ANSI escape chars in windows terminal if required
    if os.name == 'nt':
        os.system('color')
        
    lyrics = parse_lrc(lyrics_file)
    
    pygame.mixer.init()
    pygame.mixer.music.load(audio_file)
    
    clear_screen()
    GLOBAL_OFFSET = 0.0 
    
    # Show initial UI instantly so screen isn't blank
    if lyrics:
        up_lines = [l[1] for l in lyrics[0:2]]
        draw_ui("", "🎵 MUSIC STARTING 🎵", up_lines)
    
    pygame.mixer.music.play()
    
    try:
        for i, (t, line) in enumerate(lyrics):
            adjusted_time = t + GLOBAL_OFFSET
            
            while (pygame.mixer.music.get_pos() / 1000.0) < adjusted_time:
                time.sleep(0.01)
                
            # Grab lines for UI context
            prev_line = lyrics[i-1][1] if i > 0 else ""
            curr_line = line
            up_lines = [l[1] for l in lyrics[i+1:i+3]]
            
            # Print the whole UI
            draw_ui(prev_line, curr_line, up_lines)
                
        while pygame.mixer.music.get_busy():
            time.sleep(0.1)
            
    except KeyboardInterrupt:
        pass
    finally:
        pygame.mixer.quit()
        clear_screen()
        print("\n✨ Thank you for singing! ✨\n")

if __name__ == "__main__":
    audio = "Bairan (PenduJatt.Com.Se).mp3"
    text = "bairan.txt"
    play_lyrics(audio, text)
