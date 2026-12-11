'''Get a sentence using input().
Print the original sentence.
Convert the sentence into uppercase using upper().
Convert the sentence into lowercase using lower().
Convert the sentence into title case using title().
Remove extra spaces using strip().
Replace spaces with underscores using replace().
Access the first character using indexing [0].
Access the second character using indexing [1].
Repeat the sentence 3 times using the * operator.'''

sentence=input ("Enter the sentence:")
print(sentence)
print(sentence.upper()) 
print(sentence.lower())
print (sentence.title())
print (sentence.strip())
print(sentence.replace(" ", "_"))
print(sentence[0]) 
print(sentence[1])
print(sentence*3)



