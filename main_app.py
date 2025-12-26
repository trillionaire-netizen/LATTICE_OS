import webbrowser
from typing import Optional

class LatticeNode:
    def __init__(self, day_id, topic, description, file_name):
        self.day_id = day_id
        self.topic = topic
        self.desc = description
        
        # TARGETING YOUR SPECIFIC REPO FROM THE SCREENSHOT
        base_url = "https://github.com/trillionaire-netizen/DSA-journey/blob/main/"
        self.repo_link = base_url + file_name
        
        self.next: Optional['LatticeNode'] = None
        self.related: list['LatticeNode'] = []

    def add_related(self, node):
        self.related.append(node)

    def open_in_browser(self):
        print(f"🚀 Opening {self.topic} on GitHub...")
        webbrowser.open(self.repo_link)

    def show(self):
        print("\n" + "="*40)
        print(f"📍 {self.day_id}: {self.topic}")
        print(f"📝 {self.desc}")
        
        if self.next:
            print(f"👇 Next Step: {self.next.day_id} ({self.next.topic})")
        
        if self.related:
            print(f"🕸️  Connected Concepts: {[n.topic for n in self.related]}")
        print("="*40 + "\n")

# --- THE ARCHITECT SECTION ---
# 1. Define the Nodes (The Knowledge Points)
day1 = LatticeNode("Day 1", "Arrays", "Basics & Big O", "day1.py")
day2 = LatticeNode("Day 2", "Strings", "ASCII & Immutability", "day2.py")
day3 = LatticeNode("Day 3", "Two Pointers", "Optimizing Loops", "day3.py")
day4 = LatticeNode("Day 4", "Sliding Window", "Dynamic Sub-arrays", "day4.py")
day5 = LatticeNode("Day 5", "Linked Lists", "Nodes & Pointers", "day5.py")
day6 = LatticeNode("Day 6", "Binary Trees", "Recursion & Inversion", "day6.py")

# 2. Link the Timeline (Linear Path)
day1.next = day2
day2.next = day3
day3.next = day4
day4.next = day5
day5.next = day6

# 3. Create the Lattice (Cross-Links)
day2.add_related(day1)  # Strings are Arrays of chars
day5.add_related(day1)  # Linked Lists manage memory differently than Arrays
day6.add_related(day5)  # Trees are just fancy Linked Lists

# --- THE INTERFACE ---
def start_lattice():
    current = day1
    print("🌌 WELCOME TO THE DSA LATTICE 🌌")
    
    while current:
        current.show()
        choice = input(f"Command [n=next, o=open code, q=quit]: ").lower()
        
        if choice == 'o':
            current.open_in_browser()
        elif choice == 'n':
            if current.next:
                current = current.next
            else:
                print("🏁 You have reached the edge of the known universe.")
                break
        elif choice == 'q':
            break

if __name__ == "__main__":
<<<<<<< HEAD
    start_lattice()
=======
    start_lattice()
>>>>>>> b7243d47104ba60171f118800b580df86ec0623e
