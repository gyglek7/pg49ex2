def encode(message, encodedMessage):
    length = len(message)
    for i in range(1, length-1, 2):
        encodedMessage = encodedMessage + message[i]
    for j in range(0, length-1, 2):
        encodedMessage = encodedMessage + message[j]
    return encodedMessage

#main program
encodedMessage = ""
yourMessage = input("Enter a message to be encoded: ")
cypher = encode(yourMessage, encodedMessage)
print("The cyphertext of the message is: ", cypher)
