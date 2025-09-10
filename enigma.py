import collections
import re


def enigma_machine():
    # Checks for errors and takes input from user for machine settings
    while True:
        print("INPUT: ")
        machine = input().strip().upper()
        if re.match(r"^[ABC][1-5]{3}[A-Z]{3}", machine):
            break

    # Checks for errors and takes input from user for plugboard
    while True:
        plugboard = input().upper().strip().replace(" ", "").split(',')
        if plugboard == ['']:
            plugboard = []
            break
        elif len(plugboard) <= 10 and all(len(pair) == 2 and pair.isalpha() and pair[0] != pair[1] for pair in plugboard):
            break

    # Takes Text to encrypt from user
    plaintext = input().upper().replace(" ", "")

    # The list of reflectors in a dict
    reflectors = {
        'A': list("EJMZALYXVBWFCRQUONTSPIKHGD"),
        'B': list("YRUHQSLDPXNGOKMIEBFZCWVJAT"),
        'C': list("FVPJIAOYEDRZXWGCTKUQSBNMHL")}

    # The list of rotor wiring in a dict
    rotor_wiring = {
        1: list("EKMFLGDQVZNTOWYHXUSPAIBRCJ"),
        2: list("AJDKSIRUXBLHWTMCQGZNPYFVOE"),
        3: list("BDFHJLCPRTXVZNYEIWGAKMUSQO"),
        4: list("ESOVPZJAYQUIRHXLNFTGKDCMWB"),
        5: list("VZBRGITYUPSDNHLXAWMJQOFECK")}

    # A dict of the selected rotor wiring as a deque, so it can rotate
    rotor_switch = {
        'L': collections.deque(rotor_wiring[int(machine[1])].copy()),
        'M': collections.deque(rotor_wiring[int(machine[2])].copy()),
        'R': collections.deque(rotor_wiring[int(machine[3])].copy())
    }

    # A dict of the rotors as a deque, so it can rotate
    rotors = {'L': collections.deque([chr(i) for i in range(65, 91)]),
              'M': collections.deque([chr(i) for i in range(65, 91)]),
              'R': collections.deque([chr(i) for i in range(65, 91)])}
    st_rotor = [chr(i) for i in range(65, 91)]

    # Using the Starting positions given by user to rotate the rotors and the rotor wiring
    i = 0
    for j in ['L', 'M', 'R']:
        rotors[j].rotate(-(ord(machine[4 + i]) - 65))
        rotor_switch[j].rotate(-(ord(machine[4 + i]) - 65))
        i += 1

    # A dict of the notches
    notch = {1: 'Q', 2: 'E', 3: 'V', 4: 'J', 5: 'Z'}

    # The major loop to encrypt each plaintext one by one
    encrypted_text = ""
    for i in plaintext:

        # Rotate the right rotor and wiring once
        rotors['R'].rotate(-1)
        rotor_switch['R'].rotate(-1)

        # Condition to rotate the middle rotor and wiring once, if notch clicked
        if rotors['R'][0] == chr(ord(notch[int(machine[3])]) + 1):
            rotors['M'].rotate(-1)
            rotor_switch['M'].rotate(-1)

        # Condition to rotate the middle and left rotor and wiring once, if notch clicked
        elif rotors['M'][0] == chr(ord(notch[int(machine[2])])):
            rotors['L'].rotate(-1)
            rotors['M'].rotate(-1)
            rotor_switch['L'].rotate(-1)
            rotor_switch['M'].rotate(-1)

        # Set letter as plaintext letter
        letter = i

        # Loop to use plugboard
        for j in plugboard:
            if j.find(letter) != -1:
                letter = j.replace(letter, '')
                break

        # Traverse through first rotor
        letter = (rotors['R'])[st_rotor.index(letter)]
        letter = (rotor_switch['R'])[rotors['R'].index(letter)]

        # Traverse through second rotor
        letter = rotors['M'][rotors['R'].index(letter)]
        letter = (rotor_switch['M'])[rotors['M'].index(letter)]

        # Traverse through third rotor
        letter = rotors['L'][rotors['M'].index(letter)]
        letter = (rotor_switch['L'])[rotors['L'].index(letter)]

        # Traverse through reflector
        letter = reflectors[str(machine[0])][rotors['L'].index(letter)]

        # Traverse backward through third rotor
        letter = rotors['L'][st_rotor.index(letter)]
        letter = rotors['L'][rotor_switch['L'].index(letter)]

        # Traverse backward through second rotor
        letter = rotors['M'][rotors['L'].index(letter)]
        letter = rotors['M'][rotor_switch['M'].index(letter)]

        # Traverse backward through first rotor
        letter = rotors['R'][rotors['M'].index(letter)]
        letter = rotors['R'][rotor_switch['R'].index(letter)]

        # Traverse through static rotor
        letter = st_rotor[rotors['R'].index(letter)]

        # Loop to use plugboard
        for j in plugboard:
            if j.find(letter) != -1:
                letter = j.replace(letter, '')
                break
        encrypted_text += letter

    print(encrypted_text)


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    enigma_machine()
