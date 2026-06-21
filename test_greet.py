from greet import greet

def test_greet_mit_name():
    assert greet("Welt") == "Hallo, Welt!"

def test_greet_mit_anderem_namen():
    assert greet("Louis") == "Hallo, Louis!"
