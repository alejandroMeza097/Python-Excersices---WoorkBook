'''
Exercise 42:FrequencyToNote
(Solved—40 Lines)
In the previous question you converted from note name to frequency. In this question
you will write a program that reverses that process. Begin by reading a frequency
from the user. If the frequency is within one Hertz of a value listed in the table in
the previous question then report the name of the note. Otherwise report that the
frequency does not correspond to a known note. In this exercise you only need to
consider the notes listed in the table. There is no need to consider notes from other
octaves.
'''
try:
    input_frequency : float = float(input("Enter the value of the frequency in Hz : "))
    available_frequencies : dict[str,float] = {
        "C4": 261.63,
        "D4": 293.66,
        "E4": 329.63,
        "F4": 349.23,
        "G4": 392.00,
        "A4": 440.00,
        "B4": 493.88
    }

    is_frequency_founded : bool = False

    for key,frequency in available_frequencies.items():
        if abs(frequency - input_frequency) < 1.0:
            print(f"The nearest value is : {key}. Frequency : {frequency}.")
            print(f"Input frecuency : {input_frequency}")
            is_frequency_founded = True

    if not is_frequency_founded:
        print(f"The input is not a valid value.")
        
        
except ValueError as vaerr:
    print(f"Error : {vaerr}")