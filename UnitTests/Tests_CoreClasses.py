import unittest

from CoreClasses import Progression


class MyTestCase(unittest.TestCase):
    def test_Progression(self):
        # 1. Purely Diatonic, Sharps → Flats
        prog1 = Progression("", ["E", "F#m", "G#m", "A", "B", "C#m", "D#dim"], "E")
        prog1.transposeProgression("Ab")
        self.assertEqual(["Ab", "Bbm", "Cm", "Db", "Eb", "Fm", "Gdim"], prog1.progression)

        prog2 = Progression("", ["B", "C#m", "D#m", "E", "F#", "G#m", "A#dim"], "B")
        prog2.transposeProgression("Db")
        self.assertEqual(["Db", "Ebm", "Fm", "Gb", "Ab", "Bbm", "Cdim"], prog2.progression)

        # 2. Non-Diatonic Notes
        prog3 = Progression("", ["C", "Dm", "E", "F", "F#", "G", "Bb", "C"], "C")
        prog3.transposeProgression("D")
        self.assertEqual(["D", "Em", "F#", "G", "G#", "A", "C", "D"], prog3.progression)

        prog4 = Progression("", ["Am", "Bdim", "C", "Dm", "E", "F", "F#", "G", "Ab"], "A")
        prog4.transposeProgression("E")
        self.assertEqual(["Em", "F#dim", "G", "Am", "B", "C", "C#", "D", "Eb"], prog4.progression)

        # 3. Sharps → Flats With Non-Diatonic Notes
        prog5 = Progression("", ["E", "F#m", "G", "A", "Bb", "B", "C", "C#m"], "E")
        prog5.transposeProgression("Ab")
        self.assertEqual(["Ab", "Bbm", "Cb", "Db", "Ebb", "Eb", "Fb", "Fm"], prog5.progression)

        prog6 = Progression("", ["G", "A", "Bb", "B", "C", "C#", "D", "Eb"], "G")
        prog6.transposeProgression("Db")
        self.assertEqual(["Db", "Eb", "Fb", "F", "Gb", "G", "Ab", "Bbb"], prog6.progression)

        # 4. Enharmonic Edge Cases
        prog7 = Progression("", ["F#", "G#", "A#", "B", "C#", "D#", "E#"], "F#")
        prog7.transposeProgression("Gb")
        self.assertEqual(["Gb", "Ab", "Bb", "Cb", "Db", "Eb", "F"], prog7.progression)

        prog8 = Progression("", ["C#m", "D#", "E", "F#", "G#", "A", "B", "C"], "C#")
        prog8.transposeProgression("F")
        self.assertEqual(["Fm", "G", "Ab", "Bb", "C", "Db", "Eb", "Fb"], prog8.progression)

        # 5. Chord-Quality Preservation With Accidentals
        prog9 = Progression("", ["D", "F", "F#m", "G", "Gm", "A7", "Bbmaj7"], "D")
        prog9.transposeProgression("F")
        self.assertEqual(["F", "Ab", "Am", "Bb", "Bbm", "C7", "Dbmaj7"], prog9.progression)

        # 6. Full Stress Test
        prog10 = Progression("", ["B", "C#m", "D", "D#m", "E", "F", "F#", "G", "G#m", "A", "A#"], "B")
        prog10.transposeProgression("Eb")
        self.assertEqual(["Eb", "Fm", "Gb", "Gm", "Ab", "Bbb", "Bb", "Cb", "Cm", "Db", "D"], prog10.progression)

        # 7. More complex chords
        prog11 = Progression("", ["C7b5", "Dm9", "Esus4", "Faug", "F#maj7add11", "G/A", "Bbdim7/B", "Caug"], "C")
        prog11.transposeProgression("D")
        self.assertEqual(["D7b5", "Em9", "F#sus4", "Gaug", "G#maj7add11", "A/B", "Cdim7/C#", "Daug"], prog11.progression)

        prog12 = Progression("", ["Am", "Bdim", "C", "Dm", "Em", "F", "G"], "Am")
        prog12.transposeProgression("Dbm")
        self.assertEqual(["Dbm", "Ebdim", "Fb", "Gbm", "Abm", "Bbb", "Cb"], prog12.progression)

        prog13 = Progression("", ["Am", "Dm", "E", "G#dim", "F"], "Am")
        prog13.transposeProgression("Dbm")
        self.assertEqual(["Dbm", "Gbm", "Ab", "Cdim", "Bbb"], prog13.progression)

        prog14 = Progression("", ["Bbm", "Cdim", "Db", "Ebm", "Fm", "Gb", "Ab"], "Bbm")
        prog14.transposeProgression("F#m")
        self.assertEqual(["F#m", "G#dim", "A", "Bm", "C#m", "D", "E"], prog14.progression)

        prog15 = Progression("", ["Em", "F", "F#dim", "G", "D#dim"], "Em")
        prog15.transposeProgression("Abm")
        self.assertEqual(["Abm", "Bbb", "Bbdim", "Cb", "Gdim"], prog15.progression)

        prog16 = Progression("", ["C#m", "D#dim", "E", "F#m", "G#m", "A", "B"], "C#m")
        prog16.transposeProgression("Dm")
        self.assertEqual(["Dm", "Edim", "F", "Gm", "Am", "Bb", "C"], prog16.progression)


if __name__ == '__main__':
    unittest.main()
