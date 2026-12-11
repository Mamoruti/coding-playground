
from state_detector import hash_state, check_state




# assert raises an AssertionError if a condition is false.

def test_determinism():

    #Same input must always produce the same hash.

    state= "XO..X.O.."

    assert hash_state(state) == hash_state(state)


def test_different_states():
    
    # Verify that these different states produce different hashes.
    # Hash collisions are possible but extremely unlikely.

    state1 = "XO..X.O.."
    state2 = "XO...XO.."

    assert hash_state(state1) != hash_state(state2)



def test_digest_length():


    # SHA-256 produces a fixed-length 256-bit digest.
    # digest() = 32 bytes; hexdigest() = 64 characters.
    
    state = "XO..X.O.."

    
    assert len(hash_state(state)) == 32


#Correctly identify an unfamiliar state and store it
def test_new_state():
        visited= set()

        assert check_state("XO..X.O..",visited) is False
        assert len(visited) == 1


#Detect a duplicate state without increasing set size.
def test_duplicate_state():
    visited =set()
    state = "XO..X.O.."
    
    assert check_state(state,visited) is False
    assert check_state(state,visited) is True
    assert len(visited) == 1

#Check if independent aimulations maintain independent histories
def test_independent_sets():
    visited1 = set()
    visited2 = set()
    state = "XO..X.O.."

    assert check_state(state,visited1) is False
    assert check_state(state,visited2) is False



 

if __name__ == "__main__":

    test_determinism()
    test_different_states()
    test_digest_length()
    test_new_state()
    test_duplicate_state()
    test_independent_sets()

    print("All tests passed!")
