for i in range(10):
    meme_dict = {"CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "JHON CORDOBA": "Que cago algo incagable",
            "MELO": "Algo que gusta",
            "QUE CHIMBA": "Lo mas increible",
            "Q": "Que"}
    word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ").upper()
    if word in meme_dict.keys():
        print(word,meme_dict[word])
    else:
        print("Error 404")
