# Exercise 1: Take an 8 chord progression and play chords as close to a given fret as possible, on 3 strings.
# Repeat 4 times

# Exercise 2: Take a 4 chord progression and arpeggiate the chord within 4 frets after a given fret, inclusive.
# Repeat 4 times, alternating upwards and downwards

# Exercise 3: Given a root note and starting position, Play towards the root note as far up as possible in the position.
# Repeat 8 times

# Exercise 4: Given a set of 3 notes, determine what chord it is. Repeat 20 times

###


from enum import Enum, auto

import Exercises
from Tasks import PlayRootNote

class ExerciseTypes(Enum):
    FRETBOARD_MEMORIZATION = auto()
    CHORDS = auto()
    SCALES = auto()
    CAGED = auto()
    EAR_TRAINING = auto()

def main():
    testExercise = Exercises.getFourTriadsInPlaceExercise()
    testExercise.startExercise()


main()

