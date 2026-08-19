from app import select_best_ride, predict_fares

def test_select_best_ride():
    rides = [
        {"name": "Uber Auto", "fare": 100, "eta": 5, "rating": 4.5},
        {"name": "Ola Auto", "fare": 90, "eta": 8, "rating": 4.2},
        {"name": "Rapido Auto", "fare": 110, "eta": 4, "rating": 4.8}
    ]
    
    best = select_best_ride(rides)
    print(f"Best ride: {best}")
    
    # Test empty
    print(f"Best ride (empty): {select_best_ride([])}")
    
    # Test None
    print(f"Best ride (None): {select_best_ride(None)}")

if __name__ == "__main__":
    test_select_best_ride()
