import requests
from collections import defaultdict
from translate import Translator  

class TextAnalysis():

    memory = defaultdict(list)

    def __init__(self, text, owner): 

       
        TextAnalysis.memory[owner].append(self) 

        self.text = text
        self.translation = self.__translate(self.text, "ru", "en")

        self.response = self.get_answer()


    def get_answer(self):
        res = self.__translate("I don't know how to help", "en", "ru")
        return res

    def __translate(self, text, from_lang, to_lang):
        try:

            translator = Translator()
            translation = translator.translate(text, src=from_lang, dest=to_lang).text  # Используем .text для получения строки
            return translation
        except Exception as e: 
            print(f"Ошибка при переводе: {e}")
            return "Перевод не удался"
