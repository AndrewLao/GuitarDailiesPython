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
                 progression: Progression = None
                 ):
        if progression is None:
            self.progression = Progression()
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
        self.title = "Play Progression Triads"

    def setInstructions(self):
        self.instructions = "Given this chord progression, play the chords given a string set and a fret to stay near."

    def setScenario(self):
        setChoices = ["1st set (G, B, E)",
                      "2nd set (D, G, B)",
                      "3rd set (A, D, G)",
                      "4th set (E, A, D)"]

        nameKeyLine = f"{self.progression.name}, {self.progression.key}"
        setLine = random.choice(setChoices)
        fretLine = f"{Helpers.getFretName(random.randint(3, 15))} fret"
        chordsLine = " | ".join(self.progression.progression)
        self.scenario = f"{nameKeyLine}\n{setLine}\n{fretLine}\n{chordsLine}"