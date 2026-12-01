#!/usr/bin/python3

print('brenda'.upper())

# script: comandos encadeados em um único arquivo que podem ser executados em sequência, separadamente

current_language = "en_US"

msg = "Hello, World!"

if current_language == "pt_BR":
    msg = "Olá, Mundo!"
elif current_language == "it_IT":
    msg = "Ciao, Mondo!"


print(msg)