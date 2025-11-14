def generate_itinerary(destination, days):
    itinerary = {}
    for d in range(1, days+1):
        itinerary[f"Day {d}"] = [
            f"Explore top attractions in {destination}",
            "Enjoy local cuisine",
            "Leisure / shopping in the evening"
        ]
    return itinerary
