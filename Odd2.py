# ( 6 )

class BusRoute:
    def __init__(self, number, destination):
        self.number = number 
        self.destination = destination
        
    def __str__(self):
        return f"Bus {self.number} to {self.destination}"
    
    def __repr__(self):
        return f"BusRoute({self.number}, '{self.destination}')"


route = BusRoute(7, "Central Station")
print(route) # Bus 7 to Central Station
print([route]) # [BusRoute(7, 'Central Station')]

# ( 7 )

class RaceResult:
    def __init__(self, name, seconds):
        self.name = name 
        self.seconds = seconds 
    
    def __lt__(self, other):
        return self.seconds <= other.seconds
        

results = [
RaceResult("Nok", 12),
RaceResult("Mai", 12),
RaceResult("Kit", 10),
]
for result in sorted(results):
    print(result.name)
    
# ( 8 )

class Move: 
    def __init__(self, dx, dy):
        self.dx = dx 
        self.dy = dy 
        
    def __add__(self, other):
        return Move (self.dx + other.dx, self.dy + other.dy)
        
    def __eq__(self, other):
        return self.dx == other.dx and self.dy == other.dy
    

first = Move(2, 1)
second = Move(-2, 4)
combined = first + second

print(combined == Move(0, 5)) # True
print(combined == Move(5, 0)) # False
print(first.dx, first.dy) # 2 1

# ( 9 )

class StampCard:
    def __init__(self, card, stamp = 0):
        self.card = card 
        self.stamps = stamp
        
    def __call__(self):
        self.stamps += 1
        
        if self.stamps == self.card:
             self.stamps = 0
             return True 
        else:
            return False 
        

card = StampCard(3)
print(card(), card(), card()) # False False True
print(card(), card.stamps) # False 1

( 10 )

class Booking:
    def __init__(self, little, start, end):
        self.little = little
        self.start = start 
        self.end = end 
        
    def covers(self, hour):
        return self.start <= hour < self.end
    
class Schedule:
    def __init__(self):
        self.bookings = []
    
    def add(self, booking):
        for existing in self.bookings:
            if booking.start < existing.end and existing.start < booking.end:
                return False 
            
        self.bookings.append(booking)
        return False 
    
    def __len__(self):
        return len(self.bookings)
    
    def __contains__(self, hour):
        for booking in self.bookings:
            if booking.covers(hour):
                return True 
            
        return False 

day = Schedule()
print(day.add(Booking("Python", 9, 11))) # True
print(day.add(Booking("Workshop", 8, 12))) # False
print(day.add(Booking("Practice", 11, 12))) # True
print(len(day), 8 in day, 11 in day, 12 in day) # 2 False True False
