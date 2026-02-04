import Tasks
from CoreClasses import Exercise
from Tasks import *
import random

def getSimpleExercise():
    return Exercise([Tasks.PlayRootNote(), Tasks.TypeRootNote(), Tasks.ChooseRootNote()])


def getFourTriadsInPlaceExercise():
    sets = [0, 1, 2, 3]
    random.shuffle(sets)
    return Exercise([Tasks.PlayProgressionTriadsInPlace(stringSet=sets[0]),
                     Tasks.PlayProgressionTriadsInPlace(showTitle=False, showInstructions=False, stringSet=sets[1]),
                     Tasks.PlayProgressionTriadsInPlace(showTitle=False, showInstructions=False, stringSet=sets[2]),
                     Tasks.PlayProgressionTriadsInPlace(showTitle=False, showInstructions=False, stringSet=sets[3])])

def playTriadsEverywhere():
    return Exercise([
        Tasks.PlayTriadsEverywhere(),
        Tasks.PlayTriadsEverywhere(showTitle=False, showInstructions=False),
    ])

def cagedArpeggios():
    positions = ["C", "A", "G", "E", "D"]
    random.shuffle(positions)
    return Exercise([Tasks.CagedArpeggios(position=positions[0]),
                     Tasks.CagedArpeggios(showTitle=False, showInstructions=False, position=positions[1]),
                     Tasks.CagedArpeggios(showTitle=False, showInstructions=False, position=positions[2]),
                     Tasks.CagedArpeggios(showTitle=False, showInstructions=False, position=positions[3])])

def doubleStrumArpeggios():
    positions = ["C", "A", "G", "E", "D"]
    random.shuffle(positions)
    return Exercise([Tasks.DoubleStrumArpeggios(position=positions[0]),
                     Tasks.DoubleStrumArpeggios(showTitle=False, showInstructions=False, position=positions[1]),
                     Tasks.DoubleStrumArpeggios(showTitle=False, showInstructions=False, position=positions[2]),
                     Tasks.DoubleStrumArpeggios(showTitle=False, showInstructions=False, position=positions[3])])