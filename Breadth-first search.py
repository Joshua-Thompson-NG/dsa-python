# Breadth-first search
from collections import deque

graph = {"you": ["alice", "bob", "claire"], "bob": ["anuj", "peggy"], "alice": ["peggy"], "claire": ["thom", "jonny"],
         "anuj": [], "peggy": [], "thom": [], "jonny": []}

def is_seller(person):
    return person in ["alice", "bob", "claire"]
def search(name):
    search_list = deque()
    search_list += graph[name]
    searched = []
    while search_list:
        person = search_list.popleft()
        if person not in searched:
            if is_seller(person):
                print(f"Found {person}!")
                return True
            else:
                search_list += graph[person]
                searched.append(person)
    return False

search("you")
# Time complexity: O(V+E)
# Space complexity: O(V)

# GPS (basic) Implementation

stops = {
    "A": ["B", "C", "F"],
    "B": ["D"],
    "C": ["E"],
    "D": [],
    "E": ["D"],
    "F": [],
    "G": []
}

def find_stop(stop:str, start:str="A"):
    steps = 0
    if stop == start:
        print("You're already at your location")
        return True


    search_list = deque([(start,0)])
    searched = set([start])

    while search_list:
        current_stop, steps = search_list.popleft()

        if current_stop == stop:
            print(f"You've reached {stop}, in {steps} steps")
            return True

        for n in stops[current_stop]:
            if n not in searched:
                searched.add(n)
                search_list.append((n,steps + 1))

    print(f"No route found, from {start} to {stop}")
    return False

find_stop("A")