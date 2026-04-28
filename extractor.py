from dotenv import load_dotenv
from openai import OpenAI
import os
import json

load_dotenv()

class KeywordExtractor:
    def __init__(self,api_key=None):
        self.api_key = os.getenv("OPENAI_API_KEY")

        if not self.api_key:
            raise ValueError("API anahatarı bulunamadı.")
        
        self.client = OpenAI(api_key=api_key)

        self.model_id = "gpt-4o-mini"

    def extract_hastags(self,text):
        system_prompt ="""
        Sen yaratıcı bir sosyal medya uzmanısın.
        Görevin verilen metinden paylaşılacak en önemli 5 hashtag'i çıkarmak.
        Her kelimenin başında '#' olacak şekilde cevabı SADECE şu JSON formatında ver:
        {"hastags":["#tag1","#tag2",...]}

        """
        raw_hastags = self.__call_openai_api(system_prompt,text,"hastags")

        formatted_hastags = [self.format_hashtag(tag) for tag in raw_hastags]

        return formatted_hastags
    
    def extract_keywords(self,text):
        system_prompt ="""
        Sen deneyimli bir SEO uzmanısın.
        Görevin verilen metinden en önemli 5 anahtar kelimeyi çıkarmak.
        Cevabı SADECE şu JSON formatında ver:
        {"keywords":["kelime","kelime2",...]}

        """
        return self.__call_openai_api(system_prompt,text,"keywords")
      

    def __call_openai_api(self,system_prompt,text,json_key):
        print(f"AI analizi çalışıyor...({json_key})")
        try:
            response = self.client.chat.completions.create(
                model=self.model_id,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"Metin: {text}"}
                ],
                response_format={"type": "json_object"},
                temperature=0.2
            )

            raw_content = response.choices[0].message.content

            parse_content = json.loads(raw_content)

            return parse_content.get(json_key,[])
        
        except Exception as e:
            print(f"Hata oluştu: {e}")
            return []
        
    def format_hashtag(self,tag):
        clean_tag = tag.raplace(" ","").lower()

        if not clean_tag.startswith("#"):
            clean_tag =  f"#{clean_tag} "
        
        return clean_tag

def main():
    print("Test uygulaması başlatılıyor...")

    try:
        extractor = KeywordExtractor(api_key=os.getenv("OPENAI_API_KEY"))
    except ValueError as e:
        print(f"hata: {e}")
        return
    
    test_metni = """
    "Python, günümüzün en popüler programlama dillerinden biridir.
    Veri bilimi, yapay zeka ve web geliştirme gibi birçok alanda kullanılır. Django ve Flask gibi güçlü web framework'leri sayesinde, geliştiriciler hızlı ve etkili uygulamalar oluşturabilirler. """

    print(f"Analiz edilen metin: \n{test_metni}\n")

    keywords = extractor.extract_keywords(test_metni)
   
    print("Çıkarılan anahtar kelimeler:")

    for i, kelime in enumerate(keywords,1):
        print(f"{i}. {kelime}")

    hashtags = extractor.extract_hastags(test_metni)
    print("Çıkarılan hashtagler:")

    for i, hashtag in enumerate(hashtags,1):
        print(f"{i}. {hashtag}")
if __name__ == "__main__":
    main()

    