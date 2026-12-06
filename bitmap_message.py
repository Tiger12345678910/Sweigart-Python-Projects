# Tiger Mao
# December 2, 2026
# Project 3 -- Bitmap Message

bitmap = """
....................................................................
   **************   *  *** **  *      ******************************
  ********************* ** ** *  * ****************************** *
 **      *****************       ******************************
          *************          **  * **** ** ************** *
           *********            *******   **************** * *
            ********           ***************************  *
   *        * **** ***         *************** ******  ** *
               ****  *         ***************   *** ***  *
                 ******         *************    **   **  *
                 ********        *************    *  ** ***
                   ********         ********          * *** ****
                   *********         ******  *        **** ** * **
                   *********         ****** * *           *** *   *
                     ******          ***** **             ***** df  *
                     *****            **** *            ********
                    *****             ****              *********
                    ****              **                 *******   *
                    ***                                       *    *
                    **     *                    *
...................................................................."""

# Introductory text
print("Bitmap Message, by Tiger Mao")
print("Enter a message to display it on the bitmap.")

# Asks the user for a word
word = " "
while " " in word:
	word = input("> ")

# Loops through every character in the bitmap line by line and replaces
# the characters with the corresponding new_word character
# Also - prints original bitmap if user enters blank string
if word:
  for line in bitmap.splitlines():
    for i, bit in enumerate(line):
      if bit == " ":
        print(" ", end="")
      else:
        print(word[i % len(word)], end="")
    print()
else:
    print(bitmap)