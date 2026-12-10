import hashlib


def hash_state(state):


             #SHA-256 operates on bytes, not Python strings.
             # encode() converts string into bytes using UTF-8.

             # SHA-256 always produces a 256-bit (32-byte) digest,
             #regardless of the size of the input.

             # use digest() instead of hexdigest() because raw
             # bytes require less storage than hexadecimal strings.
            
            return hashlib.sha256(state.encode()).digest()




# stores unique elements and provides O(1)
# average-case membership checking.
# store fingerprints rather than the original states.

visited = set()

def check_state(state):
    fingerprint = hash_state(state)

    # Identical inputs produce identical fingerprints (determinisitic_)

    if fingerprint in visited:
        print('Dupicate state detected')
    else:
        visited.add(fingerprint)
        print("New state discovered!")



if __name__ == "__main__":

    
    # Each character represents a cell on a 3x3 board.
    # A dot represents an empty cell.

    



    states =["XO..X.O..",
         "XO...XO..",
         "XO..X.O.."
         ]





    for state in states:
         check_state(state)


    print("Unique states:", len(visited))
                        

