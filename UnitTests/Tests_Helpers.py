import unittest

from Helpers import *


class MyTestCase(unittest.TestCase):
    def test_getKeyList(self):
        self.assertEqual(["C", "G", "D", "F", "Bb", "Am", "Em", "Bm", "Dm", "Gm"], getKeyList(True, False, False))
        self.assertEqual(
            ["C", "G", "D", "F", "Bb", "Am", "Em", "Bm", "Dm", "Gm", "A", "E", "Eb", "Ab", "F#m", "C#m", "Cm", "Fm"],
            getKeyList(True, True, False))
        self.assertEqual(["A", "E", "Eb", "Ab", "F#m", "C#m", "Cm", "Fm", "B", "Db", "F#", "G#m", "Bbm", "D#m"],
                         getKeyList(False, True, True))

    def test_getRootOfKeyOrChord(self):
        self.assertEqual("A", getRootOfKeyOrChord("A"))
        self.assertEqual("A", getRootOfKeyOrChord("Am"))
        self.assertEqual("B#", getRootOfKeyOrChord("B#"))
        self.assertEqual("Bb", getRootOfKeyOrChord("Bb"))
        self.assertEqual("A", getRootOfKeyOrChord("A"))
        self.assertEqual("A#", getRootOfKeyOrChord("A#7"))
        self.assertEqual("Db", getRootOfKeyOrChord("Dbmin7b5/A"))

    def test_checkNextCharacters(self):
        self.assertEqual("a", checkNextCharacters("abc", 0, ["a", "b", "c"]))
        self.assertEqual("ab", checkNextCharacters("abc", 0, ["ab", "b", "ac"]))
        self.assertEqual("a", checkNextCharacters("abc", 0, ["a", "b", "ac"]))
        self.assertEqual("ab", checkNextCharacters("abc", 0, ["a", "ab", "ac"]))
        self.assertEqual("b", checkNextCharacters("abc", 1, ["a", "b", "ac"]))
        self.assertEqual("b", checkNextCharacters("abc", 1, ["ab", "b", "c"]))
        self.assertEqual("bc", checkNextCharacters("abc", 1, ["ab", "b", "bc"]))

    def test_getKeyOrChordQuality(self):
        self.assertEqual("MAJOR", getKeyOrChordQuality("A"))
        self.assertEqual("MINOR", getKeyOrChordQuality("Am"))
        self.assertEqual("MAJOR", getKeyOrChordQuality("C7"))
        self.assertEqual("MINOR", getKeyOrChordQuality("A#m"))
        self.assertEqual("DIMINISHED", getKeyOrChordQuality("Dbdim"))
        self.assertEqual("AUGMENTED", getKeyOrChordQuality("Dbaug"))
        self.assertEqual("MAJOR", getKeyOrChordQuality("Emaj7"))
        self.assertEqual("AUGMENTED", getKeyOrChordQuality("E+7"))
        self.assertEqual("AUGMENTED", getKeyOrChordQuality("F#aug7add9"))

    def test_getNotesInKey(self):
        self.assertEqual(["C", "D", "E", "F", "G", "A", "B"], getNotesInKey("C"))
        self.assertEqual(["C#", "D#", "E#", "F#", "G#", "A#", "B#"], getNotesInKey("C#"))
        self.assertEqual(["Bb", "C", "Db", "Eb", "F", "Gb", "Ab"], getNotesInKey("Bbm"))
        self.assertEqual(["D", "E", "F", "G", "A", "Bb", "C"], getNotesInKey("Dm"))
        self.assertEqual(["E", "F#", "G#", "A", "B", "C#", "D#"], getNotesInKey("E"))
        self.assertEqual(["Ab", "Bb", "C", "Db", "Eb", "F", "G"], getNotesInKey("Ab"))
        self.assertEqual(["F#", "G#", "A", "B", "C#", "D", "E"], getNotesInKey("F#m"))
        self.assertEqual(["Eb", "F", "Gb", "Ab", "Bb", "Cb", "Db"], getNotesInKey("Ebm"))
        self.assertEqual(["G#", "A#", "B#", "C#", "D#", "E#", "F##"], getNotesInKey("G#"))
        self.assertEqual(["Fb", "Gb", "Ab", "Bbb", "Cb", "Db", "Eb"], getNotesInKey("Fb"))
        self.assertEqual(["Db", "Eb", "Fb", "Gb", "Ab", "Bbb", "Cb"], getNotesInKey("Dbm"))

    def test_getIntervalName(self):
        self.assertEqual("Bb", getIntervalName("G", 3, 2))  # G → minor 3rd → Bb
        self.assertEqual("E", getIntervalName("C", 4, 2))  # C → major 3rd → E
        self.assertEqual("G", getIntervalName("C", 7, 4))  # C → perfect 5th → G
        self.assertEqual("C", getIntervalName("D", 10, 6))  # D → minor 7th → C
        self.assertEqual("F", getIntervalName("Eb", 2, 1))  # Eb → major 2nd → F
        self.assertEqual("C", getIntervalName("F#", 6, 4))  # F# → tritone → C
        self.assertEqual("B#", getIntervalName("A#", 2, 1))  # A# → major 2nd → B#
        self.assertEqual("G", getIntervalName("Bb", 9, 5))  # Bb → major 6th → G
        self.assertEqual("A#", getIntervalName("E", 6, 3))  # E → augmented 4th → A#
        self.assertEqual("F##", getIntervalName("G#", 11, 6))  # G# → major 7th → F##
        self.assertEqual("Fb", getIntervalName("Cb", 5, 3))  # Cb → perfect 4th → Fb
        self.assertEqual("A", getIntervalName("A", 0, 0))  # A -> unison -> A
        self.assertEqual("C#", getIntervalName("C#", 0, 0))  # C# -> unison -> C#
        self.assertEqual("Eb", getIntervalName("Fb", 11, 6))  # Fb -> major 7th -> Eb
        self.assertEqual("Ebb", getIntervalName("Fb", 10, 6))  # Fb -> minor 7th -> Ebb

    def test_getDiatonicEquivalent(self):
        self.assertEqual("C", getDiatonicEquivalent("C#", ["A", "B", "C"]))
        self.assertEqual("C#", getDiatonicEquivalent("C", ["A", "B", "C#"]))
        self.assertEqual("C", getDiatonicEquivalent("C", ["A", "B", "C"]))
        self.assertEqual("Ab", getDiatonicEquivalent("A", ["Ab", "B", "C"]))
        self.assertEqual("A", getDiatonicEquivalent("Ab", ["A", "B", "C"]))

    def test_cleanUpNote(self):
        self.assertEqual("B", cleanUpNote("B"))
        self.assertEqual("B#", cleanUpNote("B#"))
        self.assertEqual("Bb", cleanUpNote("Bb"))
        self.assertEqual("Bb", cleanUpNote("Bbb#"))
        self.assertEqual("Bb", cleanUpNote("B#bb"))
        self.assertEqual("Bbb", cleanUpNote("B#bbb"))
        self.assertEqual("B#", cleanUpNote("B##b"))


if __name__ == '__main__':
    unittest.main()