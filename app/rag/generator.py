import ollama

class Generator:

    def __init__(self, model_name: str, temperature: float, host: str):
        self.model_name = model_name
        self.temperature = temperature
        self.client = ollama.Client(host=host)

    def generate(self, query: str, chunks: list[dict]) -> str:
        context_parts = []

        for chunk in chunks:
            context_parts.append(
                f"[Источник: {chunk['file_name']}, стр. {chunk['page_number']}]\n{chunk['text'][:1000]}"
            )
        context = "\n\n".join(context_parts)

        prompt = f"""
            Ты отвечаешь строго по предоставленному контексту.

            Запрещено:
            - добавлять факты, которых нет в контексте
            - использовать свои знания
            - делать выводы, если они явно не следуют из контекста

            Правила ответа:
            1. Ответь кратко.
            2. Если сравниваешь объекты, используй только свойства, которые есть в контексте.
            3. Не используй слова "bias", "variance", если их нет в контексте.
            4. Если в контексте мало информации, напиши только то, что есть.
            5. ответ формируй на русском языке, за исключением техничных терминов

            Контекст:
            {context}

            Вопрос:
            {query}

            Ответ:
            """
        response = self.client.chat(
            model=self.model_name,
            messages=[
                {"role": "user", "content": prompt}
            ],
            options={
                "temperature": self.temperature,
                "num_predict": 200
            }
        )
        return response["message"]["content"]
        