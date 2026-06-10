#  DecodeLabs | Batch 2026 | Project 1: Rule-Based AI Chatbot

responses = {
    # Greetings
    "hello"        : "Hey there! I'm SujBot. How can I help you today?",
    "hi"           : "Hi! Great to meet you. What's on your mind?",
    "hey"          : "Hey! I'm here and ready to chat.",

    # Identity
    "who are you"  : "I'm SujBot, a rule-based AI",
    "what are you" : "I'm a chatbot powered by pure Python logic no ML, just clean rules.",

    # Capability
    "what can you do" : "I can answer basic questions, greet you, and show you how rule-based AI works.",
    "help"            : "Try asking: 'hello', 'who are you', 'what is ai', 'joke', or type 'quit' to exit.",

    # Knowledge questions
    "what is ai"       : "AI (Artificial Intelligence) is the simulation of human intelligence by machines.",
    "what is python"   : "Python is a high-level programming language loved for its simplicity and power.",

    # Fun
    "joke"    : "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
    "how are you" : "I'm running at 100% logic efficiency. Thanks for asking!",

    # Farewells (handled separately too, but kept here as friendly aliases)
    "bye"      : "Goodbye! Keep building cool things. 🚀",
    "goodbye"  : "See you later! Remember — every expert was once a beginner.",
    "thanks"   : "You're welcome! Happy to help.",
    "thank you": "Anytime! That's what I'm here for.",
}

# ── EXIT KEYWORDS ────────────────────────────────────────────
# These words will trigger the clean break (kill command).
exit_commands = {"quit", "exit", "bye", "goodbye"}


# ── SANITIZATION FUNCTION ────────────────────────────────────
# Cleans the raw user input so matching works reliably.
# .lower() → converts "HELLO" and "Hello" both to "hello"
# .strip() → removes accidental spaces before/after the text

def sanitize(raw_input):
    return raw_input.lower().strip()

# ── RESPONSE ENGINE ──────────────────────────────────────────
# Looks up the cleaned input in the dictionary.
# .get(key, default) returns the value if found,
# or the default fallback message if not found.
# This single line replaces a huge if-elif ladder!

def get_response(clean_input):
    return responses.get(clean_input, "Hmm, I don't understand that yet. Type 'help' to see what I know.")


# ── MAIN LOOP (THE HEARTBEAT) ────────────────────────────────
# while True creates an infinite loop — the bot keeps running
# until it hits a 'break' statement (the kill command).

def main():
    print("=" * 50)
    print("  SujBot — Rule-Based AI Chatbot")
    print("  DecodeLabs | Batch 2026 | Project 1")
    print("  Type 'help' for options. Type 'quit' to exit.")
    print("=" * 50)

    while True:                                    # ← infinite loop starts here

        raw_input = input("\nYou: ")               # ← get raw text from user

        clean_input = sanitize(raw_input)          # ← Phase 1: sanitize

        if not clean_input:                        # ← ignore empty Enter presses
            continue

        if clean_input in exit_commands:           # ← EXIT STRATEGY (kill command)
            print("SujBot: Goodbye! Keep coding. 👋")
            break                                  # ← breaks out of while True

        reply = get_response(clean_input)          # ← Phase 2 & 3: match + respond
        print(f"SujBot: {reply}")                 # ← display the response


# ── ENTRY POINT ──────────────────────────────────────────────
# This ensures main() only runs when YOU run this file directly,
# not when it's imported as a module by another file.

if __name__ == "__main__":
    main()
