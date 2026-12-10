
from state_detector import hash_state




# assert raises an AssertionError if a condition is false.

def test_determinism():

    #Same input must always produce the same hash.

    state= "XO..X.O.."

    assert hash_state(state) == hash_state(state)


def test_different_states():
    
    # Verify that these different states produce different hashes.
    # Hash collisions are possible but extremely unlikely.

    state1 = "XO..X.O.."
    state2 = "XO...x0.."

    assert hash_state(state1) != hash_state(state2)



def test_digest_length():


    # SHA-256 produces a fixed-length 256-bit digest.
    # digest() = 32 bytes; hexdigest() = 64 characters.
    
    state = "XO..X.O.."

    
    assert len(hash_state(state)) == 32



    

 

if __name__ == "__main__":

    test_determinism()
    test_different_states()
    test_digest_length()

    print("All tests passed!")
