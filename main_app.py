<<<<<<< HEAD
import webbrowser
class LatticeNode:
    def __init__(self,day,topic,description,file_name):
        self.day = day
        self.topic = topic
        self.desc = description
        base_url = "https://github.com/trillionaire-netizen/DSA-journey/blob/main/"
        self.repo_link = base_url + file_name

        
        
        
        self.next = None
        #for realted topics
        self.related = []
    def add_related(self,node):
        self.related.append(node)
    
    def open_browser(self):
        print(f'opening {self.topic} in Github')
        webbrowser.open(self.repo_link)
    
    def show(self):
        print("\n" + "="*40)
        print(f'Showing the day {self.day}:{self.topic}')
        print(f'{self.desc}')
        print(f'The link : {self.repo_link}')
        if self.next:
            print(f'The next topic is {self.next.day}:{self.next.topic}')
        if self.related:
            print(f'Related topics are {[n.topic for n in self.related]}')
        print('-'*11)

'''             ---THE ARCHITECT SECTION---                 '''
#creating day1 node in the lattice
day1 = LatticeNode('Day-1','Arrays and Complexity','Deal with arrays and algorithms with least time complexity','day1.py')
day2 = LatticeNode('Day-2','Strings','Strings and its programs','day2.py')

# --- THE GHOST NODES (Placeholders) ---
# We create these so the path exists, even if the files are empty for now
day3 = LatticeNode("Day 3", "Two Pointers", "Pending Upload...", "day3.py")
day4 = LatticeNode("Day 4", "Sliding Window", "Pending Upload...", "day4.py")
day5 = LatticeNode("Day 5", "Linked Lists", "Pending Upload...", "day5.py")

day6 = LatticeNode("Day 6", "Binary Trees", "Inversion Logic", "day6.py")

# 2. Link them Properly (The Continuous Chain)
day1.next = day2
day2.next = day3
day3.next = day4
day4.next = day5
day5.next = day6

# 3. Cross-Linking (The Lattice)
# Now you can make smart connections!
day5.add_related(day1) # Linked Lists relate to Arrays (Memory)
day6.add_related(day5) # Trees relate to Linked Lists (Nodes)


def start_lattice():
    current = day1
    while current:
        current.show()
        choice = input('Type O(open in browser)\n Type N(jump to next node)\n Type Q(quit and exit)')
        if 'O' in choice:
            current.open_browser()
        elif 'N' in choice:
            if current.next:
                current = current.next
            else:
                print('This is the end of the this Lattice')
                continue
        if 'Q' in choice:
            print(f'Closing {current.day}:{current.topic}')
            break
if __name__ == '__main__':
    start_lattice()
=======
import webbrowser
class LatticeNode:
    def __init__(self,day,topic,description,file_name):
        self.day = day
        self.topic = topic
        self.desc = description
        base_url = "https://github.com/trillionaire-netizen/DSA-journey/blob/main/"
        self.repo_link = base_url + file_name

        
        
        
        self.next = None
        #for realted topics
        self.related = []
    def add_related(self,node):
        self.related.append(node)
    
    def open_browser(self):
        print(f'opening {self.topic} in Github')
        webbrowser.open(self.repo_link)
    
    def show(self):
        print("\n" + "="*40)
        print(f'Showing the day {self.day}:{self.topic}')
        print(f'{self.desc}')
        print(f'The link : {self.repo_link}')
        if self.next:
            print(f'The next topic is {self.next.day}:{self.next.topic}')
        if self.related:
            print(f'Related topics are {[n.topic for n in self.related]}')
        print('-'*11)

'''             ---THE ARCHITECT SECTION---                 '''
#creating day1 node in the lattice
day1 = LatticeNode('Day-1','Arrays and Complexity','Deal with arrays and algorithms with least time complexity','day1.py')
day2 = LatticeNode('Day-2','Strings','Strings and its programs','day2.py')

day1.next = day2


def start_lattice():
    current = day1
    while current:
        current.show()
        choice = input('Type O(open in browser)\n Type N(jump to next node)\n Type Q(quit and exit)')
        if 'O' in choice:
            current.open_browser()
        elif 'N' in choice:
            if current.next:
                current = current.next
            else:
                print('This is the end of the this Lattice')
                continue
        if 'Q' in choice:
            print(f'Closing {current.day}:{current.topic}')
            break
if __name__ = '__main__':
    start_lattice()
>>>>>>> 1eb9766168c210d352ed01ea6c37364da9eba57f
