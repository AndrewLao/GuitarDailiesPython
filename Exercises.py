import Tasks
from CoreClasses import Exercise
from Tasks import *


def getSimpleExercise():
    return Exercise([Tasks.PlayRootNote(), Tasks.TypeRootNote(), Tasks.ChooseRootNote()])


def getFourTriadsInPlaceExercise():
    return Exercise([Tasks.PlayProgressionTriadsInPlace(),
                     Tasks.PlayProgressionTriadsInPlace(showTitle=False, showInstructions=False),
                     Tasks.PlayProgressionTriadsInPlace(showTitle=False, showInstructions=False),
                     Tasks.PlayProgressionTriadsInPlace(showTitle=False, showInstructions=False)])
