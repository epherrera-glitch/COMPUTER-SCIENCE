class Flashcard:
    def __init__(self,question:str,answer:str):
        self.question = question
        self.answer = answer
#El print es un metodo de impresion solo para la computadora lo siguiente que esvribo en la linea 6 es lo que manda a escribir en un sitio web por ejemplo
    def __str__ (self):
        return f"Question: {self.question}\nAnswer: {self.answer}"

'''class Flashcard:
    def __init__(self, question: str, answer: str):
        self.question = question
        self.__answer = answer  # PRIVATE variable

    # Getter (Accessor)
    def get_answer(self) -> str:
        return self.__answer

    # Setter (Mutator) with IF logic (validation)
    def set_answer(self, new_answer: str) -> None:
        if not isinstance(new_answer, str) or not new_answer.strip():
            print("Access Denied: Answer cannot be empty.")
        else:
            self.__answer = new_answer

    def __str__(self) -> str:
        return f"Question: {self.question}\nAnswer: {self.__answer}"'''


