
import random

print("=== Encryption Program ===")

random_words = ["a", "b", "c", "d", "e", "f", "g", "h",
                "i", "j", "k", "l", "m", "n", "o", "p"]

try:
    encription_mode = int(input("Enter your mode (1 = encoding, 2 = decoding): "))

    if encription_mode == 1:
        print("ENCODING MESSAGE!..")

        text_to_encode = input("Enter your message: ")

        converting = text_to_encode.split()
        encoded_words = []

        for word in converting:

            if len(word) < 3:
                reversing = word[::-1]
                encoded_words.append(reversing)

            else:
                first_char = word[0]
                remaining_chars = word[1:]

                rearranged = remaining_chars + first_char

                mix1 = random.choices(random_words, k=3)
                mixing_words1 = "".join(mix1)

                mix2 = random.choices(random_words, k=3)
                mixing_words2 = "".join(mix2)

                final_mix = mixing_words1 + rearranged + mixing_words2

                encoded_words.append(final_mix)

        final_message = " ".join(encoded_words)
        print("Encoded message:", final_message)


    elif encription_mode == 2:
        print("DECODING YOUR MESSAGE!")

        getting_decode = input("Enter you encoded words: ")
        spliting_decoded_words = getting_decode.split()
        decoded_words = []

        for word2 in spliting_decoded_words:
            if len(word2) < 3:
                reversing2 = word2[::-1]
                decoded_words.append(reversing2)

            else:
                removing1 = word2[3:-3]
                rem1 = removing1[-1]
                rem2 = removing1[:-1]
                mix_rem = rem1 + rem2

                decoded_words.append(mix_rem)

        final_message2 = " ".join(decoded_words)
        print(f"Your decoded message is: {final_message2}")
                
    else:
        print("Invalid mode selected. Choose 1 or 2.")

except ValueError:
    print("Invalid input. Please enter a valid mode.")
