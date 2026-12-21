import re 
class TextNormalization:
    def __init__(self,data):
        if type(data) == str:
            self.data = data
        else:
            exit()
    def remove_html_tags(self)->str:
        self.data =re.sub(r'</?[a-zA-Z0-9]+>','',self.data)
    def remove_urls(self)->str:
        self.data = re.sub(r'https?://www\.[a-zA-Z0-9]+\.[a-zA-Z0-9]{2,}','',self.data)
    def remove_lowercase(self)->str:
        self.data = self.data.lower()
    def expand_contractions(self)->str:
        import contractions
        self.data = contractions.fix(self.data)