# calC (Omni-Converter)

> 🏆 **$100 prize — Best Constraint Mastery** at a hackathon. Built under hard constraints: max 650 lines, zero imports, built-in Python only.

A comprehensive, lightweight, and zero-dependency Python toolkit for a wide variety of data conversions. This application is built using *only* built-in Python functions, requiring no external libraries or installations.

It features a clean, reliable, menu-driven interface that is impossible to crash with invalid input.

---

## Core Constraints

- **Line Budget**: Max 650 lines  
- **No-Import Rookie**: Only built-in functions — no libraries  
- **Domain**: Basic tools only — calculators, converters, generators  
- **No External Dependencies**

--- 

## 🚀 Core Features

The toolkit is organized into five distinct, high-value modules:

### 🏠 1. Daily Life Converters

A suite of tools for common, everyday calculations.

  * **Temperature:** Celsius, Fahrenheit, and Kelvin.
  * **Length & Distance:** Kilometers/Miles, Meters/Feet.
  * **Weight & Mass:** Kilograms/Pounds.
  * **Cooking (Volume):** Liters/US Cups.
  * **Time Units:** Days, Hours, Minutes, and Seconds.

### 💻 2. Tech & Data Converters

Tools for programmers, students, and IT professionals.

  * **Number Base Converter:** Converts decimal integers to Binary (Base-2) and Hexadecimal (Base-16).
  * **Time Formatter:** Converts a total number of seconds (e.g., `90000`) into a formatted `HH:MM:SS` string (e.g., `25:00:00`).
  * **Data Size:** Converts between Megabytes (MB), Gigabytes (GB), and Terabytes (TB).

### 🔡 3. Text & Language Tools

A set of powerful converters that transform text data.

  * **Case Converter:** Instantly converts any string to `UPPERCASE` or `lowercase`.
  * **Text-to-Stats Converter:** An analyzer that takes a block of text and outputs:
      * Word Count
      * Character Count
      * Line Count
  * **Morse Code Converter:** A full-featured tool to convert text to Morse code and Morse code back to text.

### ❤️ 4. Health & Fitness Tools

Usable tools for personal health tracking.

  * **BMI (Body Mass Index) Calculator:** A robust tool that accepts weight in **kg or lbs** and height in **meters or feet/inches**, handling all sub-conversions internally.

### 💰 5. Finance Tools

A unique "manual-mode" converter for financial calculations.

  * **Set Rate:** The user first sets a manual conversion rate (e.g., `1 USD = 83.5 INR`).
  * **Convert:** Once the rate is set, the user can perform unlimited conversions in both directions (e.g., Base -\> Target and Target -\> Base).

-----

## 🖥️ How to Run

1.  Ensure you have Python 3 installed.
2.  Save the complete code as a single file (e.g., `omni_converter.py`).
3.  Run from your terminal:
    ```bash
    python3 omni_converter.py
    ```
4.  Follow the on-screen prompts.

-----

## ⌨️ Example Usage

The application is fully menu-driven. Here is a sample of the main menu and the Finance Tool:

```text
==================================================
    🏅 Welcome to the 🏅 Omni-Converter Toolkit 🏅
==================================================

╔════════════════════════════════════════════════╗
║            OMNI-CONVERTER TOOLKIT            ║
╠════════════════════════════════════════════════╣
║  1. 🏠 Daily Life Converters                 ║
║  2. 💻 Tech & Data Converters                ║
║  3. 🔡 Text & Language Tools                 ║
║  4. ❤️ Health & Fitness Tools                ║
║  5. 💰 Finance Tools                          ║
║  6. 🏁 Exit                                      ║
╚════════════════════════════════════════════════╝
  Enter your choice (1-6): 5

==================================================
    🏅 Finance Tools 🏅
==================================================
  (This tool requires you to set the rate manually)

  Current Rate: 1 Base Currency = [NOT SET] Target Currency
  1) Set / Update Rate
  2) Convert: Base -> Target
  3) Convert: Target -> Base
  4) Back to Main Menu
  Enter your choice (1-4): 1
  Enter new rate (e.g., 83.5): 83.5
  [Success] Rate set to: 83.5

  Rate: 83.5 | 1) Set 2) B->T 3) T->B 4) Back
  Enter yours choice (1-4): 2
  Enter amount in Base Currency: 100
  [Result] 8350.0 (Target Currency)

  Rate: 83.5 | 1) Set 2) B->T 3) T->B 4) Back
  Enter your choice (1-4): 3
  Enter amount in Target Currency: 25050
  [Result] 300.0 (Base Currency)
```
