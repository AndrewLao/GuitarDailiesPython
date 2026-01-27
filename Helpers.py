import random

def selection(choices: list[str], printChoices: bool = True, returnText: str = True):
    choiceMapping = {}
    choicesUpper = []
    for i, choice in enumerate(choices):
        if printChoices:
            print(f"{i+1}: {choice}")
        choiceMapping[str(i+1)] = choice
        choicesUpper.append(choice.upper())
    isDone = False
    while not isDone:
        response = input("Enter your choice: ")
        if response.upper() in choicesUpper:
            if returnText:
                return choices[choicesUpper.index(response.upper())]
            else:
                return choicesUpper.index(response.upper())
        elif response in choiceMapping.keys():
            if returnText:
                return choiceMapping[response]
            else:
                return int(response)
        else:
            print("Invalid selection! Try again.")


# Will return a random key using given difficulty settings. Defaults to using all keys equally.
def getRandomKey(useEasy=True, useMedium=True, useHard=True, useMajor=True, useMinor=True):
    keyList = getKeyList(useEasy, useMedium, useHard, useMajor, useMinor)
    return random.choice(keyList)


# Gets a list of keys based on difficulty settings. Defaults to having all keys.
def getKeyList(useEasy=True, useMedium=True, useHard=True, useMajor=True, useMinor=True):
    easyMajKeys = ["C", "G", "D", "F", "Bb"]
    easyMinKeys = ["Am", "Em", "Bm", "Dm", "Gm"]
    mediumMajKeys = ["A", "E", "Eb", "Ab"]
    mediumMinKeys = ["F#m", "C#m", "Cm", "Fm"]
    hardMajKeys = ["B", "Db", "F#"]
    hardMinKeys = ["G#m", "Bbm", "D#m"]
    keys = (easyMajKeys if useEasy and useMajor else [])
    keys += (easyMinKeys if useEasy and useMinor else [])
    keys += (mediumMajKeys if useMedium and useMajor else [])
    keys += (mediumMinKeys if useMedium and useMinor else [])
    keys += (hardMajKeys if useHard and useMajor else [])
    keys += (hardMinKeys if useHard and useMinor else [])
    if len(keys) == 0:
        raise ValueError("No possible keys provided")
    return keys


# Given a key or chord, returns the root note
def getRootOfKeyOrChord(keyOrChord):
    root = keyOrChord[0]
    if len(keyOrChord) > 1 and keyOrChord[1] in ("b", "#"):
        root += keyOrChord[1]
        if len(keyOrChord) > 2 and keyOrChord[2] in ("b", "#"):
            root += keyOrChord[2]
    return root

# Given a chord, returns the root note if specified, otherwise None (e.g Ab/G)
def getBassOfChord(chord: str):
    for candidate in getAllPossibleNotes():
        if chord != candidate and chord.endswith(candidate):
            return candidate
    return None



# Given a string and position, returns the first candidate in a list of candidates that the string contains
# immediately after the position. If it matches multiple candidates, returns the longest candidate.
def checkNextCharacters(string: str, start: int, candidates: list[str]):
    comparison = string[start:]
    sortedCandidates = sorted(candidates, key=len, reverse=True)
    for candidate in sortedCandidates:
        if len(comparison) >= len(candidate) and comparison.startswith(candidate):
            return candidate
    return None


# Given a key or chord, returns the quality of the underlying triad
def getKeyOrChordQuality(keyOrChord):
    root = getRootOfKeyOrChord(keyOrChord)
    if root == keyOrChord:
        return "MAJOR"
    quality = checkNextCharacters(keyOrChord, len(root), ["maj", "dim", "aug", "+", "m", ""])
    match quality:
        case "maj":
            return "MAJOR"
        case "dim":
            return "DIMINISHED"
        case "aug":
            return "AUGMENTED"
        case "+":
            return "AUGMENTED"
        case "m":
            return "MINOR"
    return "MAJOR"


# Returns all notes in order, starting from A
def getAllNotesInOrder(useFlats=False):
    if useFlats:
        return ["A", "Bb", "B", "C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab"]
    return ["A", "A#", "B", "C", "C#", "D", "D#", "E", "F", "F#", "G", "G#"]

def getAllPossibleNotes():
    return ["Ab", "A", "A#", "Bb", "B", "B#",
            "Cb", "C", "C#", "Db", "D", "D#",
            "Eb", "E", "E#", "Fb", "F", "F#", "Gb", "G", "G#"]

# Returns all natural notes, starting from A
def getNaturalNotes():
    return ["A", "B", "C", "D", "E", "F", "G"]


# Returns the positive distance each note has from A.
def getRelativeNoteIntervals():
    return {"Abb": 10, "Ab": 11, "A": 0, "A#": 1,  "A##": 2,
            "Bbb": 0,  "Bb": 1, "B": 2,  "B#": 3,  "B##": 4,
            "Cbb": 1,  "Cb": 2, "C": 3,  "C#": 4,  "C##": 5,
            "Dbb": 3,  "Db": 4, "D": 5,  "D#": 6,  "D##": 7,
            "Ebb": 5,  "Eb": 6, "E": 7,  "E#": 8,  "E##": 9,
            "Fbb": 6,  "Fb": 7, "F": 8,  "F#": 9,  "F##": 10,
            "Gbb": 8,  "Gb": 9, "G": 10, "G#": 11, "G##": 0
            }


# Given a root, a half tone difference, and an interval difference, returns the name of the note that is that interval
# away. For example, a major 3rd from D would half a half tone difference of 4 and an interval difference of 2
def getIntervalName(root: str, halfToneDifference: int, intervalDistance: int):
    naturalNotes = getNaturalNotes()
    rootNatural = naturalNotes.index(root[0])
    intervalNaturalNote = naturalNotes[(rootNatural + intervalDistance) % len(naturalNotes)]
    relativeNoteIntervals = getRelativeNoteIntervals()
    rootToNaturalNoteDistance = (relativeNoteIntervals[intervalNaturalNote] - relativeNoteIntervals[root]) % 12
    differential = (halfToneDifference - rootToNaturalNoteDistance)
    if differential > 6:
        differential -= 12
    if differential < -6:
        differential += 12
    intervalNote = intervalNaturalNote
    if differential > 0:
        intervalNote += ("#" * differential)
    if differential < 0:
        intervalNote += ("b" * -differential)
    return intervalNote


# Returns the name of the notes in a given key
def getNotesInKey(key: str):
    root = getRootOfKeyOrChord(key)
    quality = getKeyOrChordQuality(key)
    distances = [0, 2, 4, 5, 7, 9, 11]
    if quality == "MINOR":
        distances = [0, 2, 3, 5, 7, 8, 10]
    scaleNotes = []
    for interval, distance in enumerate(distances):
        scaleNotes.append(getIntervalName(root, distance, interval))
    return scaleNotes


# Given a key, returns whether the key uses sharps or flats in the scale
def keyUsesSharps(key: str):
    if key in ("G", "Em", "D", "Bm", "A", "F#m", "E", "C#m", "B", "G#m", "F#", "D#m", "C#", "A#m"):
        return True
    return False

def transposeChord(chord: str, originalKey: str, transposedKey: str):
    originalScale = getNotesInKey(originalKey)
    transposedScale = getNotesInKey(transposedKey)
    relativeNoteIntervals = getRelativeNoteIntervals()
    chordRoot = getRootOfKeyOrChord(chord)
    chordDetails = ""
    if len(chord) > len(chordRoot):
        chordDetails = chord[len(chordRoot):]
    if chordRoot in originalScale:
        chordIndex = originalScale.index(chordRoot)
        transposedChordRoot = transposedScale[chordIndex]
    else:
        diatonicEquivalent = getDiatonicEquivalent(chordRoot, originalScale)
        diatonicChordIndex = originalScale.index(diatonicEquivalent)
        transposedChordRoot = transposedScale[diatonicChordIndex]
        differential = relativeNoteIntervals[chordRoot] - relativeNoteIntervals[diatonicEquivalent]
        if differential > 6:
            differential -= 12
        if differential < -6:
            differential += 12
        if differential > 0:
            transposedChordRoot += ("#" * differential)
        if differential < 0:
            transposedChordRoot += ("b" * -differential)
        transposedChordRoot = cleanUpNote(transposedChordRoot)
    chordBass = getBassOfChord(chordDetails)
    if chordBass is not None:
        chordDetails = chordDetails.replace(chordBass, "")
        chordDetails += transposeChord(chordBass, originalKey, transposedKey)
    return transposedChordRoot + chordDetails


def getDiatonicEquivalent(note: str, scale: list[str]):
    for degree in scale:
        if note[0] == degree[0]:
            return degree

def cleanUpNote(note: str):
    while "#" in note and "b" in note:
        note = note.replace("#", "", 1)
        note = note.replace("b", "", 1)
    return note

def getFretName(position: int):
    suffix = "th"
    if position // 10 != 1:
        if position % 10 == 1:
            suffix = "st"
        elif position % 10 == 2:
            suffix = "nd"
        elif position % 10 == 3:
            suffix = "rd"
    return f"{position}{suffix}"