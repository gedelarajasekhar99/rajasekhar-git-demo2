class Room:
    def __init__(self, name, length, width):
        self.name = name
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def __str__(self):
        return f"{self.name} ({self.length}m x {self.width}m) | Area: {self.area()} m²"


class Floor:
    def __init__(self, floor_number):
        self.floor_number = floor_number
        self.rooms = []

    def add_room(self, room):
        self.rooms.append(room)

    def total_area(self):
        return sum(room.area() for room in self.rooms)

    def __str__(self):
        output = f"\nFloor {self.floor_number}\n"
        output += "-" * 20 + "\n"
        for room in self.rooms:
            output += str(room) + "\n"
        output += f"Total Floor Area: {self.total_area()} m²\n"
        return output


class Building:
    def __init__(self, name):
        self.name = name
        self.floors = []

    def add_floor(self, floor):
        self.floors.append(floor)

    def total_area(self):
        return sum(floor.total_area() for floor in self.floors)

    def __str__(self):
        output = f"Building: {self.name}\n"
        output += "=" * 30 + "\n"
        for floor in self.floors:
            output += str(floor)
        output += f"\nTotal Building Area: {self.total_area()} m²"
        return output


# -------- Example Usage --------
building = Building("Office Building")

floor1 = Floor(1)
floor1.add_room(Room("Reception", 6, 5))
floor1.add_room(Room("Office 1", 4, 4))

floor2 = Floor(2)
floor2.add_room(Room("Conference Room", 8, 6))
floor2.add_room(Room("Office 2", 4, 4))

building.add_floor(floor1)
building.add_floor(floor2)

print(building)
