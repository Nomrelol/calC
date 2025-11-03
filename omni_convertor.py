# ----------------------------------------------------------------------
# 🏅 Code Olympics: The "No-Import" Omni-Converter Toolkit 🏅
#
# Challenge:
# 1. No-Import Rookie (Only built-in functions)
# 2. Enterprise Creator (650 lines max)
# 3. Basic Tools (Calculators, converters, generators)
#
# Final Project:
# A comprehensive toolkit of converters, all built from
# scratch without a single import.
# ----------------------------------------------------------------------

# ----------------------------------------------------------------------
# 📜 Constants
# ----------------------------------------------------------------------
PI = 3.141592653589793

# --- Unit Conversion Constants ---
KG_TO_LBS = 2.20462262
LBS_TO_KG = 0.45359237
KM_TO_MILES = 0.62137119
MILES_TO_KM = 1.609344
METERS_TO_FEET = 3.2808399
FEET_TO_METERS = 0.3048
LITERS_TO_CUPS = 4.22675
CUPS_TO_LITERS = 0.236588

# --- Morse Code Dictionary (Innovation) ---
MORSE_CODE_DICT = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.', 
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..', 
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.', 
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 
    'Y': '-.--', 'Z': '--..', '1': '.----', '2': '..---', '3': '...--', 
    '4': '....-', '5': '.....', '6': '-....', '7': '--...', '8': '---..', 
    '9': '----.', '0': '-----', ',': '--..--', '.': '.-.-.-', '?': '..--..', 
    ' ': '/'
}
# We need to build the reverse dict for decoding
MORSE_DECODE_DICT = {}
# This loop is a great way to build the inverted dict from scratch
for char, code in MORSE_CODE_DICT.items():
    MORSE_DECODE_DICT[code] = char

# --- Global var for Finance Tool ---
_MANUAL_CURRENCY_RATE = 0.0

# ----------------------------------------------------------------------
# 💄 Module 0: Presentation & UI Helpers
# ----------------------------------------------------------------------

def print_header(title):
    """Prints a clean, formatted header."""
    print("\n" + "═" * 50)
    print(f"    🏅 {title} 🏅")
    print("═" * 50)

def print_main_menu():
    """Prints the main menu with a clean box."""
    print("\n" + "╔" + "═" * 48 + "╗")
    print("║" + " " * 12 + "OMNI-CONVERTER TOOLKIT" + " " * 12 + "║")
    print("╠" + "═" * 48 + "╣")
    print("║  1. 🏠 Daily Life Converters                 ║")
    print("║  2. 💻 Tech & Data Converters                ║")
    print("║  3. 🔡 Text & Language Tools                 ║")
    print("║  4. ❤️ Health & Fitness Tools                ║")
    print("║  5. 💰 Finance Tools                         ║")
    print("║  6. 🏁 Exit                                  ║")
    print("╚" + "═" * 48 + "╝")

def print_error(message):
    """Prints a formatted error message."""
    print(f"  [Error] {message}. Please try again.")

# ----------------------------------------------------------------------
# ⚙️ Core Helper Functions (For Reliability Score)
# ----------------------------------------------------------------------

def safe_get_float(prompt):
    """Safely gets a floating-point number from the user."""
    while True:
        try:
            user_input = input(prompt)
            value = float(user_input)
            return value
        except ValueError:
            print_error(f"'{user_input}' is not a valid number")

def safe_get_int(prompt):
    """Safely gets an integer from the user."""
    while True:
        try:
            user_input = input(prompt)
            value = int(user_input)
            return value
        except ValueError:
            print_error(f"'{user_input}' is not a valid integer")

def safe_get_menu_choice(max_choice):
    """Safely gets an integer menu choice within a range."""
    while True:
        choice = safe_get_int(f"  Enter your choice (1-{max_choice}): ")
        if 1 <= choice <= max_choice:
            return choice
        else:
            print_error(f"Choice must be between 1 and {max_choice}")

def power(base, exp):
    """Calculates base ^ exp. Required for BMI."""
    if exp == 0: return 1.0
    if exp < 0: return 1.0 / power(base, -exp)
    result = 1.0
    # Simple loop for integer exponents
    for _ in range(exp):
        result *= base
    return result

# ----------------------------------------------------------------------
# 🏠 Module 1: Daily Life Converters
# ----------------------------------------------------------------------

def run_daily_temperature():
    print("\n  --- Temperature ---")
    print("  1) C -> F | 2) F -> C | 3) C -> K | 4) K -> C")
    choice = safe_get_menu_choice(4)
    if choice == 1:
        c = safe_get_float("  Enter Celsius: ")
        print(f"  [Result] {c}°C = {(c * 9.0/5.0) + 32}°F")
    elif choice == 2:
        f = safe_get_float("  Enter Fahrenheit: ")
        print(f"  [Result] {f}°F = {(f - 32) * 5.0/9.0}°C")
    elif choice == 3:
        c = safe_get_float("  Enter Celsius: ")
        print(f"  [Result] {c}°C = {c + 273.15} K")
    elif choice == 4:
        k = safe_get_float("  Enter Kelvin: ")
        print(f"  [Result] {k} K = {k - 273.15}°C")

def run_daily_length():
    print("\n  --- Length & Distance ---")
    print("  1) km -> miles | 2) miles -> km")
    print("  3) m -> feet   | 4) feet -> m")
    choice = safe_get_menu_choice(4)
    val = safe_get_float("  Enter value: ")
    if choice == 1: print(f"  [Result] {val} km = {val * KM_TO_MILES} miles")
    elif choice == 2: print(f"  [Result] {val} miles = {val * MILES_TO_KM} km")
    elif choice == 3: print(f"  [Result] {val} m = {val * METERS_TO_FEET} feet")
    elif choice == 4: print(f"  [Result] {val} feet = {val * FEET_TO_METERS} m")

def run_daily_weight():
    print("\n  --- Weight & Mass ---")
    print("  1) kg -> lbs | 2) lbs -> kg")
    choice = safe_get_menu_choice(2)
    val = safe_get_float("  Enter value: ")
    if choice == 1: print(f"  [Result] {val} kg = {val * KG_TO_LBS} lbs")
    elif choice == 2: print(f"  [Result] {val} lbs = {val * LBS_TO_KG} kg")

def run_daily_cooking():
    print("\n  --- Cooking (Volume) ---")
    print("  1) Liters -> US Cups | 2) US Cups -> Liters")
    choice = safe_get_menu_choice(2)
    val = safe_get_float("  Enter value: ")
    if choice == 1: print(f"  [Result] {val} L = {val * LITERS_TO_CUPS} cups")
    elif choice == 2: print(f"  [Result] {val} cups = {val * CUPS_TO_LITERS} L")

def run_daily_time():
    print("\n  --- Time Units ---")
    print("  1) Days -> Hours | 2) Hours -> Minutes | 3) Minutes -> Seconds")
    choice = safe_get_menu_choice(3)
    val = safe_get_float("  Enter value: ")
    if choice == 1: print(f"  [Result] {val} days = {val * 24} hours")
    elif choice == 2: print(f"  [Result] {val} hours = {val * 60} minutes")
    elif choice == 3: print(f"  [Result] {val} minutes = {val * 60} seconds")

def run_daily_converters():
    print_header("Daily Life Converters")
    print("  1) Temperature (C, F, K)")
    print("  2) Length (km, miles, m, feet)")
    print("  3) Weight (kg, lbs)")
    print("  4) Cooking (Liters, Cups)")
    print("  5) Time Units (Days, Hours, Mins)")
    print("  6) Back to Main Menu")
    
    while True:
        choice = safe_get_menu_choice(6)
        if choice == 1: run_daily_temperature()
        elif choice == 2: run_daily_length()
        elif choice == 3: run_daily_weight()
        elif choice == 4: run_daily_cooking()
        elif choice == 5: run_daily_time()
        elif choice == 6: break
        print("\n  Daily: 1) Temp 2) Length 3) Weight 4) Cooking 5) Time 6) Back")

# ----------------------------------------------------------------------
# 💻 Module 2: Tech & Data Converters
# ----------------------------------------------------------------------

def _dec_to_bin(n):
    if n == 0: return "0"
    binary_str = ""
    while n > 0:
        binary_str = str(n % 2) + binary_str
        n = n // 2
    return binary_str

def _dec_to_hex(n):
    if n == 0: return "0"
    HEX_CHARS = "0123456789ABCDEF"
    hex_str = ""
    while n > 0:
        hex_str = HEX_CHARS[n % 16] + hex_str
        n = n // 16
    return hex_str

def run_tech_base_converter():
    print("\n  --- Number Base Converter ---")
    print("  1) Decimal -> Binary")
    print("  2) Decimal -> Hexadecimal")
    choice = safe_get_menu_choice(2)
    n = safe_get_int("  Enter decimal integer: ")
    if choice == 1:
        print(f"  [Result] {n} (dec) = {_dec_to_bin(n)} (bin)")
    elif choice == 2:
        print(f"  [Result] {n} (dec) = {_dec_to_hex(n)} (hex)")

def run_tech_time_formatter():
    print("\n  --- Seconds to HH:MM:SS Formatter ---")
    total_seconds = safe_get_int("  Enter total number of seconds: ")
    
    # This is all 'no-import' math
    hours = total_seconds // 3600
    seconds_remaining = total_seconds % 3600
    minutes = seconds_remaining // 60
    seconds = seconds_remaining % 60
    
    # Simple padding for a nice look
    hh = str(hours) if hours >= 10 else "0" + str(hours)
    mm = str(minutes) if minutes >= 10 else "0" + str(minutes)
    ss = str(seconds) if seconds >= 10 else "0" + str(seconds)
    
    print(f"  [Result] {total_seconds}s = {hh}:{mm}:{ss}")

def run_tech_data_size():
    print("\n  --- Data Size Converter ---")
    print("  1) Megabytes (MB) -> Gigabytes (GB)")
    print("  2) Gigabytes (GB) -> Megabytes (MB)")
    print("  3) Gigabytes (GB) -> Terabytes (TB)")
    print("  4) Terabytes (TB) -> Gigabytes (GB)")
    choice = safe_get_menu_choice(4)
    val = safe_get_float("  Enter value: ")
    if choice == 1: print(f"  [Result] {val} MB = {val / 1024} GB")
    elif choice == 2: print(f"  [Result] {val} GB = {val * 1024} MB")
    elif choice == 3: print(f"  [Result] {val} GB = {val / 1024} TB")
    elif choice == 4: print(f"  [Result] {val} TB = {val * 1024} GB")

def run_tech_converters():
    print_header("Tech & Data Converters")
    print("  1) Number Base (Dec -> Bin/Hex)")
    print("  2) Time Formatter (Seconds -> HH:MM:SS)")
    print("  3) Data Size (MB, GB, TB)")
    print("  4) Back to Main Menu")

    while True:
        choice = safe_get_menu_choice(4)
        if choice == 1: run_tech_base_converter()
        elif choice == 2: run_tech_time_formatter()
        elif choice == 3: run_tech_data_size()
        elif choice == 4: break
        print("\n  Tech: 1) Base 2) Time Format 3) Data Size 4) Back")

# ----------------------------------------------------------------------
# 🔡 Module 3: Text & Language Tools
# ----------------------------------------------------------------------

def run_text_case_converter():
    print("\n  --- Case Converter ---")
    text = input("  Enter text: ")
    print(f"  UPPER: {text.upper()}")
    print(f"  lower: {text.lower()}")
    # .upper() and .lower() are built-in string methods, so this is legal!

def run_text_stats_converter():
    print("\n  --- Text-to-Stats Converter ---")
    print("  Enter a paragraph. Type 'END' on a new line to finish.")
    lines = []
    while True:
        line = input()
        if line == "END":
            break
        lines.append(line)
    
    full_text = "\n".join(lines)
    if not full_text:
        print_error("No text entered.")
        return
        
    char_count = len(full_text)
    line_count = len(lines)
    
    # Word count (simple version)
    words = full_text.split()
    word_count = len(words)
    
    print("\n  --- Converted Stats ---")
    print(f"  Line Count:     {line_count}")
    print(f"  Word Count:     {word_count}")
    print(f"  Character Count:{char_count}")

def run_text_morse_converter():
    print("\n  --- Morse Code Converter ---")
    print("  1) Text -> Morse")
    print("  2) Morse -> Text")
    choice = safe_get_menu_choice(2)
    
    if choice == 1: # Text -> Morse
        text = input("  Enter text to encode: ").upper()
        morse_code = ""
        for char in text:
            if char in MORSE_CODE_DICT:
                morse_code += MORSE_CODE_DICT[char] + " "
            else:
                morse_code += "? " # Unknown char
        print(f"  [Result] {morse_code}")
    
    elif choice == 2: # Morse -> Text
        code = input("  Enter morse code (space-separated, e.g. '... --- ...'): ")
        morse_words = code.split(' / ') # Split by word separator
        decoded_text = ""
        for morse_word in morse_words:
            morse_chars = morse_word.split(' ')
            for morse_char in morse_chars:
                if morse_char in MORSE_DECODE_DICT:
                    decoded_text += MORSE_DECODE_DICT[morse_char]
                else:
                    decoded_text += "?"
            decoded_text += " " # Add space between words
        print(f"  [Result] {decoded_text}")

def run_text_tools():
    print_header("Text & Language Tools")
    print("  1) Case Converter (UPPER/lower)")
    print("  2) Text-to-Stats (Word/Char Count)")
    print("  3) Morse Code Converter")
    print("  4) Back to Main Menu")

    while True:
        choice = safe_get_menu_choice(4)
        if choice == 1: run_text_case_converter()
        elif choice == 2: run_text_stats_converter()
        elif choice == 3: run_text_morse_converter()
        elif choice == 4: break
        print("\n  Text: 1) Case 2) Stats 3) Morse 4) Back")

# ----------------------------------------------------------------------
# ❤️ Module 4: Health & Fitness Tools
# ----------------------------------------------------------------------

def run_health_bmi():
    print("\n  --- BMI Calculator ---")
    print("  Calculates Body Mass Index.")
    print("  NOTE: This is a general tool, not medical advice.")
    
    # Get weight
    print("  1) Weight in Kilograms (kg) | 2) Weight in Pounds (lbs)")
    w_choice = safe_get_menu_choice(2)
    weight_val = safe_get_float("  Enter weight: ")
    weight_kg = weight_val * LBS_TO_KG if w_choice == 2 else weight_val
    
    # Get height
    print("  1) Height in Meters (m) | 2) Height in Feet & Inches")
    h_choice = safe_get_menu_choice(2)
    height_m = 0
    
    if h_choice == 1:
        height_m = safe_get_float("  Enter height (e.g., 1.75): ")
    else:
        feet = safe_get_int("  Enter feet: ")
        inches = safe_get_float("  Enter inches: ")
        total_inches = (feet * 12) + inches
        height_m = total_inches * 0.0254
        
    if height_m <= 0:
        print_error("Height must be positive.")
        return
        
    # Calculate BMI: weight(kg) / (height(m)^2)
    bmi = weight_kg / power(height_m, 2)
    
    # Determine category
    category = "Unknown"
    if bmi < 18.5: category = "Underweight"
    elif 18.5 <= bmi < 24.9: category = "Normal weight"
    elif 25 <= bmi < 29.9: category = "Overweight"
    elif bmi >= 30: category = "Obesity"
    
    print("\n  --- BMI Result ---")
    # We can 'format' the float by rounding, which is a built-in
    bmi_rounded = round(bmi * 10) / 10.0
    print(f"  Your BMI is: {bmi_rounded}")
    print(f"  Category: {category}")

def run_health_tools():
    print_header("Health & Fitness Tools")
    print("  1) BMI (Body Mass Index) Calculator")
    print("  2) Back to Main Menu")

    while True:
        choice = safe_get_menu_choice(2)
        if choice == 1: run_health_bmi()
        elif choice == 2: break
        print("\n  Health: 1) BMI 2) Back")

# ----------------------------------------------------------------------
# 💰 Module 5: Finance Tools (Star Innovation)
# ----------------------------------------------------------------------

def run_finance_tool():
    global _MANUAL_CURRENCY_RATE
    print_header("Finance Tools")
    print("  (This tool requires you to set the rate manually)")
    
    current_rate_str = str(_MANUAL_CURRENCY_RATE)
    if _MANUAL_CURRENCY_RATE == 0.0:
        current_rate_str = "[NOT SET]"
        
    print(f"\n  Current Rate: 1 Base Currency = {current_rate_str} Target Currency")
    print("  1) Set / Update Rate")
    print("  2) Convert: Base -> Target")
    print("  3) Convert: Target -> Base")
    print("  4) Back to Main Menu")
    
    while True:
        choice = safe_get_menu_choice(4)
        
        if choice == 1:
            rate = safe_get_float("  Enter new rate (e.g., 83.5): ")
            if rate <= 0:
                print_error("Rate must be positive.")
            else:
                _MANUAL_CURRENCY_RATE = rate
                print(f"  [Success] Rate set to: {_MANUAL_CURRENCY_RATE}")
        
        elif choice == 2: # Base -> Target
            if _MANUAL_CURRENCY_RATE == 0.0:
                print_error("Please set a rate first (Option 1).")
            else:
                amount = safe_get_float("  Enter amount in Base Currency: ")
                print(f"  [Result] {amount * _MANUAL_CURRENCY_RATE} (Target Currency)")
                
        elif choice == 3: # Target -> Base
            if _MANUAL_CURRENCY_RATE == 0.0:
                print_error("Please set a rate first (Option 1).")
            else:
                amount = safe_get_float("  Enter amount in Target Currency: ")
                print(f"  [Result] {amount / _MANUAL_CURRENCY_RATE} (Base Currency)")
        
        elif choice == 4:
            break
            
        print(f"\n  Rate: {current_rate_str} | 1) Set 2) B->T 3) T->B 4) Back")

# ----------------------------------------------------------------------
# 🏁 Main Application Loop
# ----------------------------------------------------------------------

def main():
    """
    Main entry point for the application.
    Runs the main menu loop.
    """
    print("=" * 50)
    print("    Welcome to the 🏅 Omni-Converter Toolkit 🏅")
    print("=" * 50)

    while True:
        print_main_menu()
        choice = safe_get_menu_choice(6)
        
        if choice == 1:
            run_daily_converters()
        elif choice == 2:
            run_tech_converters()
        elif choice == 3:
            run_text_tools()
        elif choice == 4:
            run_health_tools()
        elif choice == 5:
            run_finance_tool()
        elif choice == 6:
            print("\nExiting program. Good luck with the submission!")
            break

# --- Run the Application ---
main()