#!/usr/bin/env python3
"""First Aid Guide - searchable first-aid steps for common home injuries."""
import sys

GUIDES = {
    "minor cut": ["Wash your hands.", "Clean the cut gently with clean water.", "Apply pressure with a clean cloth to stop bleeding.", "Apply antiseptic and cover with a clean bandage.", "See a doctor if bleeding does not stop or the cut is deep."],
    "burn": ["Cool the burn under clean running water for at least 10 minutes.", "Do NOT apply toothpaste, butter or ice directly.", "Cover loosely with a clean cloth or cling film.", "Take paracetamol for pain if needed.", "See a doctor for large, blistering or face/hand burns."],
    "nosebleed": ["Sit up and lean slightly forward.", "Pinch the soft part of the nose for 10-15 minutes.", "Breathe through your mouth.", "Do NOT tilt your head back.", "See a doctor if bleeding lasts over 30 minutes."],
    "sprain": ["Rest the injured part - do not put weight on it.", "Apply a cold pack wrapped in cloth for 15 minutes.", "Bandage snugly but not too tight.", "Keep the limb raised on a pillow.", "See a doctor if you cannot move it or swelling is severe."],
    "choking": ["Encourage the person to cough.", "Give 5 firm back blows between the shoulder blades.", "If that fails, give 5 abdominal thrusts.", "Call emergency services immediately if breathing stops.", "Do NOT put your fingers blindly in the mouth."],
    "fever": ["Rest and drink plenty of fluids.", "Take paracetamol as per the packet dose.", "Sponge with lukewarm (not cold) water.", "See a doctor if fever is over 103F (39.4C) or lasts more than 3 days."],
}

def search(keyword):
    keyword = keyword.lower().strip()
    return {k: v for k, v in GUIDES.items() if keyword in k or keyword in " ".join(v).lower()}

def show(topic):
    steps = GUIDES.get(topic)
    if not steps: raise ValueError(f"No guide for '{topic}'. Topics: {', '.join(GUIDES)}")
    return steps

def demo():
    print("First Aid Guide - Topics:", ", ".join(GUIDES))
    for topic in ["burn", "nosebleed"]:
        print(f"\n--- {topic.title()} ---")
        for i, step in enumerate(show(topic), 1): print(f"  {i}. {step}")
    print("\nSearch 'bleed' finds:", ", ".join(search("bleed")))
    print("\nIMPORTANT: This guide is for basic first aid only. For serious injuries, call emergency services (India: 112) at once.")

def main():
    if "--demo" in sys.argv: demo(); return
    print("Topics:", ", ".join(GUIDES))
    while True:
        q = input("\nEnter a topic or keyword (or 'exit'): ").strip().lower()
        if q in ("exit", "quit"): print("Stay safe!"); break
        results = search(q)
        if not results: print("No match. Try: cut, burn, nosebleed, sprain, choking, fever.")
        for topic, steps in results.items():
            print(f"\n--- {topic.title()} ---")
            for i, step in enumerate(steps, 1): print(f"  {i}. {step}")
        print("\nFor serious injuries, call emergency services (India: 112) at once.")

if __name__ == "__main__":
    main()
