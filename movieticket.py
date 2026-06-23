class Ticket:
    def __init__(self, movie, seats_available, seats_requested):
        self.movie = movie
        self.allocated = min(seats_available, seats_requested)

        if seats_requested <= seats_available:
            self.message = "All seats available"
        else:
            self.message = "Partial seats available"

    def display(self):
        print("Movie:", self.movie)
        print("Allocated Seats:", self.allocated)
        print("Message:", self.message)


t1 = Ticket("Avengers", 10, 5)
t1.display()

t2 = Ticket("Batman", 4, 8)
t2.display()