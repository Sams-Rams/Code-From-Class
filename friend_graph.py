#Graph representation of friend relationships

#Adjacency List
friends = {
    "Liam": ["Emma", "Raj"],
    "Emma" : ["Chen", "Liam", "Sofia"],
    "Chen" : ["Noah", "Emma", "Sofia"],
    "Sofia" : ["Emma", "Chen", "Aiko"],
    "Aiko" : ["Sofia", "Noah", "Priya"],
    "Noah" : ["Aiko", "Chen"],
    "Priya" : ["Aiko", "Raj"],
    "Raj" : ["Liam", "Priya"]
}

import json

#with open automatically makes sure the buffer empties at the end of writing
#and closes the file once the program is done
with open("graph.json", "w") as file:
    json.dump(friends, file, indent=2)

#To load the graph back in
with open("graph.json", "r") as file:
    graph = json.load(file)

print(type(graph))


#Breadth First Search

def bfs(network, source):
    visited = {}
    distance = {}
    predecessor = {}

    #Setup
    for node in network:
        visited[node] = False
        distance[node] = float("inf")
        predecessor[node] = None

    #setup the source
    visited[source] = True
    distance[source] = 0

    queue = [source]

    while queue != []:
        front = queue.pop(0)

        for neighbor in network[front]:
            if not visited[neighbor]:
                visited[neighbor] = True
                distance[neighbor] = distance[front] + 1
                predecessor[neighbor] = front
                queue.append(neighbor)

    return distance, predecessor


if __name__ == "__main__":
    d, p = bfs(friends, "Liam")
    print(d)
    print(p)