import random
import json

import Helpers
from Helpers import getNotesInKey, getDiatonicEquivalent, getRelativeNoteIntervals, cleanUpNote


class Task:
    def __init__(self,
                 taskKey: str | None = None,
                 answer: str | None = None,
                 answerChoices: list[str] = None,
                 showTitle: bool = True,
                 showInstructions: bool = True):
        self.taskKey = taskKey
        self.answer = answer
        self.answerChoices = answerChoices
        self.showTitle = showTitle
        self.showInstructions = showInstructions
        self.title = None
        self.instructions = None
        self.scenario = None
        self.prepData()
        self.setTitle()
        self.setInstructions()
        self.setScenario()

    def prepData(self): pass

    def setTitle(self): pass

    def setInstructions(self): pass

    def setScenario(self): pass

    def startTask(self):
        if self.showTitle:
            print("-"*40)
            print(self.title)
            print()
        if self.showInstructions:
            print(self.instructions)
            print()
        print(self.scenario)
        print()
        print()
        isDone = False
        while not isDone:
            if self.answerChoices is not None:
                if self.answer is None:
                    print("ERROR: THERE ARE ANSWER CHOICES BUT NO ANSWER. ABORTING")
                    return
                choices = []
                printChoices = True
                for choice in self.answerChoices:
                    choices.append(choice)
                if self.answer not in choices:
                    choices.append(self.answer)
                random.shuffle(choices)
                if Helpers.selection(choices, printChoices=printChoices).upper() == self.answer.upper():
                    return
                else:
                    print("Wrong! Try again.")
                    printChoices = False
            elif self.answer is None:
                input("Press enter when you are finished.")
                return
            else:
                response = input("Enter your answer here: ")
                if response.upper() != self.answer.upper():
                    print("Wrong! Try again.")
                else:
                    return






class Exercise:
    def __init__(self, tasks: list[Task], randomizeOrder: bool = False,
                 showTitleOnce: bool = False, showInstructionsOnce: bool = False):
        self.tasks = tasks
        self.randomizeOrder = randomizeOrder
        if randomizeOrder:
            random.shuffle(tasks)
        if showTitleOnce:
            for task in tasks[1:]:
                task.showTitle = False
        if showInstructionsOnce:
            for task in tasks[1:]:
                task.showInstructions = False

    def startExercise(self):
        for i, task in enumerate(self.tasks):
            print(f"EXERCISE {i+1}:")
            task.startTask()


class Progression:
    def __init__(self, name: str = None, progression: list[str] = None, originalKey: str = None):
        if name is not None:
            self.name = name
            self.progression = progression
            self.key = originalKey
        else:
            self.setRandomProgression()

    def setRandomProgression(self):
        with open("Progressions.json", "r") as readFile:
            progressionJson = json.load(readFile)
        chosenProgression = random.choice(progressionJson)
        self.name = chosenProgression["NAME"]
        self.progression = chosenProgression["CHORDS"]
        self.key = chosenProgression["KEY"]

    def splitProgression(self, size):
        progressionParts = []
        progressionPart = []
        for chord in self.progression:
            progressionPart.append(chord)
            if len(progressionPart) == size:
                progressionParts.append(progressionPart)
                progressionPart = []
        return progressionParts

    def transposeProgression(self, key: str):
        transposedProgression = []
        for chord in self.progression:
            transposedProgression.append(Helpers.transposeChord(chord, self.key, key))
        self.key = key
        self.progression = transposedProgression

    def randomizeKey(self):
        isMajor = (Helpers.getKeyOrChordQuality(self.key) == "MAJOR")
        self.transposeProgression(Helpers.getRandomKey(useMajor=isMajor, useMinor=not isMajor))

    def getProgression(self, length: int = None):
        progressionToUse = self.progression
        if length is None:
            length = len(progressionToUse)
        return progressionToUse[0:length]

    def getRandomProgressionPart(self, length: int):
        return self.splitProgression(length)
