import webbrowser
import database
from typing import Optional

class LatticeNode:
    def __init__(self,id, day_id, topic, description, file_name):
        self.id = id
        self.day_id = day_id
        self.topic = topic
        self.desc = description
        
        # TARGETING YOUR SPECIFIC REPO FROM THE SCREENSHOT
        base_url = "github.com/trillionaire-netizen/DSA-journey/blob/main/"
        self.repo_link = base_url + file_name
        
        self.next: Optional['LatticeNode'] = None
        self.related: list['LatticeNode'] = []


    def add_related(self, node):
        self.related.append(node)

    def open_in_browser(self):
        print(f"🚀 Opening {self.topic} on GitHub...")
        print(f'{self.repo_link}')
        webbrowser.open(self.repo_link)

    def show(self):
        print("\n" + "="*40)
        print(f"📍 {self.id} {self.day_id}: {self.topic}")
        print(f"📝 {self.desc}")
        
        if self.next:
            print(f"👇 Next Step: {self.next.day_id} ({self.next.topic})")
        
        if self.related:
            print(f"🕸️  Connected Concepts: {[n.topic for n in self.related]}")
        print("="*40 + "\n")

# --- THE ARCHITECT SECTION ---
# 1. Define the Nodes (The Knowledge Points)
#day1 = LatticeNode("Day 1", "Arrays", "Basics & Big O", "day1.py")
#day2 = LatticeNode("Day 2", "Strings", "ASCII & Immutability", "day2.py")
#day3 = LatticeNode("Day 3", "Two Pointers", "Optimizing Loops", "day3.py")
#day4 = LatticeNode("Day 4", "Sliding Window", "Dynamic Sub-arrays", "day4.py")
#day5 = LatticeNode("Day 5", "Linked Lists", "Nodes & Pointers", "day5.py")
#day6 = LatticeNode("Day 6", "Binary Trees", "Recursion & Inversion", "day6.py")
#day7 = LatticeNode("Day 7", "Recursion", "The Lazy Manager", "day7.py")
#day8 = LatticeNode("Day 8", "Merge Sort", "Divide and Rule Strategy", "day7.py")
#
## 2. Link the Timeline (Linear Path)
#day1.next = day2
#day2.next = day3
#day3.next = day4
#day4.next = day5
#day5.next = day6
#day6.next = day7
#day7.next = day8
# 3. Create the Lattice (Cross-Links)
#day2.add_related(day1)  # Strings are Arrays of chars
#day5.add_related(day1)  # Linked Lists manage memory differently than Arrays
#day6.add_related(day5)  # Trees are just fancy Linked Lists
#day6.add_related(day7)
#day8.add_related(day7)

#builds the lattice each time we boot us our software
def build_lattice():
    #import raw data
    raw_data = database.fetch_all_nodes()
    if not raw_data:
        return None
    
    #looping to create a node of the data in the TriDB and linking them
    head = None
    nxt = None
    for row in raw_data:
        new_node = LatticeNode(row[0],row[1],row[2],row[3],row[4])

        #the main conditionals
        if not head:
            head = new_node
        else:
            nxt.next = new_node
        
        nxt = new_node
    return head
    
    
    


#add new node
def add_new_day_wizard(head_node):
    print('Welcome to Add New Day Wizard')
    day = input('Enter the Day ID')
    topic = input('Enter the Topic name')
    desc = input('Enter the Topic Description')
    fname = input('Enter the File Name(ends with .py)')
    new_node = LatticeNode(day,topic,desc,fname)
    if not head_node:
        head_node = new_node
        return new_node
    temp = head_node
    while temp.next:
        temp=temp.next
    temp.next=new_node
    print(f'Successfully linked {day} after {temp.day_id}')
    return head_node

# --- THE INTERFACE ---
def start_lattice():
    current = build_lattice()
    print("🌌 WELCOME TO THE DSA LATTICE 🌌")
    
    while current:
        current.show()
        choice = input(f"Command [n=next, o=open code, q=quit, a=add new day wizard]: ").lower()
        
        if choice == 'o':
            current.open_in_browser()
        elif choice == 'n':
            if current.next:
                current = current.next
            else:
                print("🏁 You have reached the edge of the known universe.")
        elif choice == 'a':
            add_new_day_wizard(current)
        elif choice == 'q':
            break

if __name__ == "__main__":
    start_lattice()
