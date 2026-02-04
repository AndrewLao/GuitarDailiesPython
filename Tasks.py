import random

import Helpers
from CoreClasses import Task, Progression
from Helpers import getRandomKey


#region Test Exercises
class PlayRootNote(Task):
    def prepData(self):
        if self.taskKey is None:
            self.taskKey = getRandomKey(True, False, False)

    def setTitle(self):
        self.title = "Play the Root Note"

    def setInstructions(self):
        self.instructions = "Of the given key, play the root note of the key."

    def setScenario(self):
        self.scenario = self.taskKey


class TypeRootNote(Task):
    def prepData(self):
        if self.taskKey is None:
            self.taskKey = getRandomKey(True, False, False)
        self.answer = Helpers.getRootOfKeyOrChord(self.taskKey)

    def setTitle(self):
        self.title = "Type the Root Note"

    def setInstructions(self):
        self.instructions = "Of the given key, what is the root note of the key?"

    def setScenario(self):
        self.scenario = self.taskKey


class ChooseRootNote(Task):
    def prepData(self):
        if self.taskKey is None:
            self.taskKey = getRandomKey(True, False, False)
        self.answer = Helpers.getRootOfKeyOrChord(self.taskKey)
        notesInKey = Helpers.getNotesInKey(self.taskKey)
        self.answerChoices = []
        while len(self.answerChoices) < 4:
            candidate = random.choice(notesInKey)
            if candidate != self.taskKey and candidate not in self.answerChoices:
                self.answerChoices.append(candidate)

    def setTitle(self):
        self.title = "Type the Root Note"

    def setInstructions(self):
        self.instructions = "Of the given key, what is the root note of the key?"

    def setScenario(self):
        self.scenario = self.taskKey
#endregion


class PlayProgressionTriadsInPlace(Task):
    def __init__(self,
                 taskKey: str | None = None,
                 showTitle: bool = True,
                 showInstructions: bool = True,
                 progression: Progression = None,
                 fret: int | None = None,
                 stringSet: int | None = None
                 ):
        if progression is None:
            self.progression = Progression()
        else:
            self.progression = progression

        if taskKey is None:
            self.progression.randomizeKey()
        else:
            self.progression.transposeProgression(taskKey)

        self.fret = fret
        self.stringSet = stringSet

        super().__init__(taskKey=taskKey, showTitle=showTitle, showInstructions=showInstructions)

    def prepData(self):
        if self.taskKey is None:
            self.taskKey = getRandomKey(True, False, False)
        if self.fret is None:
            self.fret = random.randint(3, 15)
        if self.stringSet is None:
            self.stringSet = random.randint(0, 3)

    def setTitle(self):
        self.title = "Play Progression Triads"

    def setInstructions(self):
        self.instructions = "Given this chord progression, play the chords given a string set and a fret to stay near."

    def setScenario(self):
        setChoices = ["1st set (G, B, E)",
                      "2nd set (D, G, B)",
                      "3rd set (A, D, G)",
                      "4th set (E, A, D)"]


        nameKeyLine = f"{self.progression.name}, {self.progression.key}"
        setLine = setChoices[self.stringSet]
        fretLine = f"{Helpers.getFretName(self.fret)} fret"
        chordsLine = " | ".join(self.progression.progression)
        self.scenario = f"{nameKeyLine}\n{setLine}\n{fretLine}\n{chordsLine}"

class PlayTriadsEverywhere(Task):
    def __init__(self,
                 taskKey: str | None = None,
                 showTitle: bool = True,
                 showInstructions: bool = True,
                 progression: Progression = None,
                 ):
        if progression is None:
            self.progression = Progression()
            self.progression.progression = self.progression.getProgression(4)
        else:
            self.progression = progression

        if taskKey is None:
            self.progression.randomizeKey()
        else:
            self.progression.transposeProgression(taskKey)
        super().__init__(taskKey=taskKey, showTitle=showTitle, showInstructions=showInstructions)

    def prepData(self):
        if self.taskKey is None:
            self.taskKey = getRandomKey(True, False, False)

    def setTitle(self):
        self.title = "Play Chords Everywhere"

    def setInstructions(self):
        self.instructions = "Given this chord progression, play the chords in the 4 lowest positions on each string set. "
        self.instructions += "Alternate between ascending and descending."

    def setScenario(self):
        nameKeyLine = f"{self.progression.name}, {self.progression.key}"
        chordsLine = " | ".join(self.progression.progression)
        self.scenario = f"{nameKeyLine}\n{chordsLine}"

class CagedArpeggios(Task):
    def __init__(self,
                 taskKey: str | None = None,
                 showTitle: bool = True,
                 showInstructions: bool = True,
                 progression: Progression = None,
                 stringSet: int | None = None,
                 position: str | None = None
                 ):
        if progression is None:
            self.progression = Progression()
        else:
            self.progression = progression

        if taskKey is None:
            self.progression.randomizeKey()
        else:
            self.progression.transposeProgression(taskKey)

        self.stringSet = stringSet
        self.position = position
        super().__init__(taskKey=taskKey, showTitle=showTitle, showInstructions=showInstructions)

    def prepData(self):
        if self.taskKey is None:
            self.taskKey = getRandomKey(True, False, False)
        if self.stringSet is None:
            self.stringSet = random.randint(0, 2)
        if self.position is None:
            self.position = random.choice(["C", "A", "G", "E", "D"])

    def setTitle(self):
        self.title = "CAGED Arpeggios"

    def setInstructions(self):
        self.instructions = "Given this chord progression, CAGED position, and set of 4 strings, play the arpeggio of "
        self.instructions += "the chords on those strings, staying in the CAGED position. "
        self.instructions += "Alternate between ascending and descending."

    def setScenario(self):
        setChoices = ["1st set (D, G, B, E)",
                      "2nd set (A, D, G, B)",
                      "3rd set (E, A, D, G)"]

        nameKeyLine = f"{self.progression.name}, {self.progression.key}"
        setPosLine = f"{setChoices[self.stringSet]}, \"{self.position}\" position"
        chordsLine = " | ".join(self.progression.progression)
        self.scenario = f"{nameKeyLine}\n{setPosLine}\n{chordsLine}"

class DoubleStrumArpeggios(Task):
    def __init__(self,
                 taskKey: str | None = None,
                 showTitle: bool = True,
                 showInstructions: bool = True,
                 progression: Progression = None,
                 position: str | None = None
                 ):
        if progression is None:
            self.progression = Progression()
            self.progression.progression = self.progression.getProgression(4)
        else:
            self.progression = progression

        if taskKey is None:
            self.progression.randomizeKey()
        else:
            self.progression.transposeProgression(taskKey)

        self.position = position
        super().__init__(taskKey=taskKey, showTitle=showTitle, showInstructions=showInstructions)

    def prepData(self):
        if self.taskKey is None:
            self.taskKey = getRandomKey(True, False, False)
        if self.position is None:
            self.position = random.choice(["C", "A", "G", "E", "D"])

    def setTitle(self):
        self.title = "Double Strum Arpeggios"

    def setInstructions(self):
        self.instructions = "Given this chord progression and CAGED position, play through the scale, playing notes in"
        self.instructions += "the chord twice and notes not in the chord once. "
        self.instructions += "Alternate between ascending and descending."

    def setScenario(self):

        nameKeyLine = f"{self.progression.name}, {self.progression.key}"
        posLine = f"\"{self.position}\" position"
        chordsLine = " | ".join(self.progression.progression)
        self.scenario = f"{nameKeyLine}\n{posLine}\n{chordsLine}"
